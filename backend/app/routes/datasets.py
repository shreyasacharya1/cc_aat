import os
import uuid
from datetime import datetime

import pandas as pd
from fastapi import APIRouter, File, HTTPException, Query, UploadFile

from app.core.database import repository, sanitize_for_json
from app.services.analysis_pipeline import analysis_pipeline
from app.services.recommendation import RecommendationEngine
from app.utils.data_validator import parse_uploaded_file, validate_dataset
from app.utils.sample_data import generate_sample_dataset, get_sample_dataset_path

router = APIRouter(prefix="/api", tags=["datasets"])

sessions: dict[str, dict] = {}
recommendation_engine = RecommendationEngine()


@router.post("/upload")
async def upload_dataset(file: UploadFile = File(...)):
    """Upload a CSV/Excel dataset, analyze it, and persist the session."""
    try:
        df = await parse_uploaded_file(file)
        return _create_session_from_dataframe(df, file.filename or "uploaded_dataset")
    except HTTPException:
        raise
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc


@router.get("/sample")
async def load_sample_dataset():
    """Load the built-in sample dataset, analyze it, and persist the session."""
    try:
        path = get_sample_dataset_path()
        if not os.path.exists(path):
            generate_sample_dataset()
        df = pd.read_csv(path)
        return _create_session_from_dataframe(df, "sample_dataset.csv")
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc


@router.post("/analyze/{session_id}")
async def trigger_analysis(session_id: str):
    """Re-run analysis for a previously uploaded dataset."""
    session = _get_session_or_404(session_id)
    rows = repository.get_dataset_rows(session_id)
    if rows is None:
        rows = session.get("dataset_rows")
    if not rows:
        raise HTTPException(status_code=404, detail="Dataset rows not found for this session")

    df = pd.DataFrame(rows)
    analysis = sanitize_for_json(analysis_pipeline.run(df))
    session["analysis"] = analysis
    session["updated_at"] = datetime.utcnow().isoformat()
    sessions[session_id] = session
    repository.update_analysis(session_id, analysis)
    return {"session_id": session_id, "analysis": analysis}


@router.get("/session/{session_id}")
async def get_session(session_id: str):
    """Retrieve a previous analysis session."""
    return _get_session_or_404(session_id)


@router.get("/results/{session_id}")
async def get_results(session_id: str):
    """Retrieve only the analysis results for a session."""
    session = _get_session_or_404(session_id)
    return {"session_id": session_id, "analysis": session.get("analysis")}


@router.get("/sessions")
async def list_sessions():
    """List all analysis sessions."""
    persisted = repository.list_sessions()
    if persisted:
        return persisted
    return [
        {
            "session_id": sid,
            "dataset_id": s["dataset_id"],
            "filename": s["filename"],
            "row_count": s["row_count"],
            "created_at": s["created_at"],
        }
        for sid, s in sorted(sessions.items(), key=lambda item: item[1]["created_at"], reverse=True)
    ]


@router.get("/search")
async def search_keywords(
    session_id: str = Query(...),
    q: str = Query(""),
    year_start: int = Query(None),
    year_end: int = Query(None),
    category: str = Query(None),
    sort_by: str = Query("frequency"),
    min_growth: float = Query(None),
):
    """Search and filter keywords with various criteria."""
    session = _get_session_or_404(session_id)
    keywords = list(session.get("analysis", {}).get("keywords", []))

    if q:
        keywords = [k for k in keywords if q.lower() in k["keyword"].lower()]
    if year_start:
        keywords = [k for k in keywords if k.get("first_year", 0) >= year_start]
    if year_end:
        keywords = [k for k in keywords if k.get("last_year", 9999) <= year_end]
    if category:
        keywords = [k for k in keywords if category.lower() in str(k.get("category", "")).lower()]
    if min_growth is not None:
        keywords = [k for k in keywords if k.get("growth_pct", 0) >= min_growth]

    if sort_by == "frequency":
        keywords.sort(key=lambda x: x.get("frequency", 0), reverse=True)
    elif sort_by == "growth":
        keywords.sort(key=lambda x: x.get("growth_pct", 0), reverse=True)
    elif sort_by == "recency":
        keywords.sort(key=lambda x: x.get("last_year", 0), reverse=True)

    return {"keywords": keywords, "total": len(keywords)}


@router.post("/recommend")
async def get_recommendations(payload: dict):
    """Get topic recommendations based on user input."""
    topic = payload.get("topic", "")
    session_id = payload.get("session_id", "")

    if not topic:
        raise HTTPException(status_code=400, detail="Topic is required")

    if session_id:
        session = sessions.get(session_id) or repository.get_session(session_id)
        if session:
            return recommendation_engine.recommend(topic, session.get("analysis", {}))
    return recommendation_engine.recommend_basic(topic)


def _create_session_from_dataframe(df: pd.DataFrame, filename: str) -> dict:
    validation = validate_dataset(df)
    if not validation["valid"]:
        raise HTTPException(status_code=400, detail=validation["errors"])

    session_id = str(uuid.uuid4())
    dataset_id = str(uuid.uuid4())
    analysis = sanitize_for_json(analysis_pipeline.run(df))
    created_at = datetime.utcnow().isoformat()
    dataset_rows = sanitize_for_json(df.to_dict(orient="records"))
    session = {
        "session_id": session_id,
        "dataset_id": dataset_id,
        "created_at": created_at,
        "filename": filename,
        "row_count": len(df),
        "columns": list(df.columns),
        "validation": validation,
        "analysis": analysis,
    }

    sessions[session_id] = {**session, "dataset_rows": dataset_rows}
    repository.save_session(session, dataset_rows, analysis)

    return {
        "session_id": session_id,
        "dataset_id": dataset_id,
        "row_count": len(df),
        "validation": validation,
        "analysis": analysis,
    }


def _get_session_or_404(session_id: str) -> dict:
    if session_id in sessions:
        return sessions[session_id]
    session = repository.get_session(session_id)
    if session:
        return session
    raise HTTPException(status_code=404, detail="Session not found")
