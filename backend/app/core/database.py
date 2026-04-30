from datetime import datetime
from typing import Any

import numpy as np
import pandas as pd

try:
    from pymongo import MongoClient
    from pymongo.errors import PyMongoError
except ImportError:
    MongoClient = None
    PyMongoError = Exception

from app.core.config import get_settings


def sanitize_for_json(value: Any) -> Any:
    if isinstance(value, dict):
        return {str(k): sanitize_for_json(v) for k, v in value.items()}
    if isinstance(value, list):
        return [sanitize_for_json(v) for v in value]
    if isinstance(value, tuple):
        return [sanitize_for_json(v) for v in value]
    if isinstance(value, (np.integer,)):
        return int(value)
    if isinstance(value, (np.floating,)):
        return None if np.isnan(value) else float(value)
    if isinstance(value, np.ndarray):
        return sanitize_for_json(value.tolist())
    if isinstance(value, (pd.Timestamp, datetime)):
        return value.isoformat()
    if pd.isna(value):
        return None
    return value


class MongoRepository:
    def __init__(self):
        settings = get_settings()
        self.enabled = bool(settings.mongodb_uri)
        self.client = None
        self.db = None

        if self.enabled:
            if MongoClient is None:
                raise RuntimeError("pymongo is required when MONGODB_URI is configured")
            self.client = MongoClient(settings.mongodb_uri, serverSelectionTimeoutMS=5000)
            self.db = self.client[settings.mongodb_database]
            self._ensure_indexes()

    def _ensure_indexes(self):
        self.db.sessions.create_index("session_id", unique=True)
        self.db.datasets.create_index("dataset_id", unique=True)
        self.db.analysis_results.create_index("session_id", unique=True)

    def ping(self) -> bool:
        if not self.enabled:
            return False
        try:
            self.client.admin.command("ping")
            return True
        except PyMongoError:
            return False

    def save_session(self, session: dict, dataset_rows: list[dict], analysis: dict) -> None:
        if not self.enabled:
            return

        session_doc = sanitize_for_json({**session, "updated_at": datetime.utcnow()})
        dataset_doc = sanitize_for_json({
            "dataset_id": session["dataset_id"],
            "session_id": session["session_id"],
            "filename": session["filename"],
            "row_count": session["row_count"],
            "columns": session.get("columns", []),
            "rows": dataset_rows,
            "created_at": session["created_at"],
        })
        analysis_doc = sanitize_for_json({
            "session_id": session["session_id"],
            "dataset_id": session["dataset_id"],
            "analysis": analysis,
            "created_at": session["created_at"],
            "updated_at": datetime.utcnow(),
        })

        self.db.sessions.update_one({"session_id": session["session_id"]}, {"$set": session_doc}, upsert=True)
        self.db.datasets.update_one({"dataset_id": session["dataset_id"]}, {"$set": dataset_doc}, upsert=True)
        self.db.analysis_results.update_one({"session_id": session["session_id"]}, {"$set": analysis_doc}, upsert=True)

    def update_analysis(self, session_id: str, analysis: dict) -> None:
        if not self.enabled:
            return
        cleaned = sanitize_for_json({"analysis": analysis, "updated_at": datetime.utcnow()})
        self.db.analysis_results.update_one({"session_id": session_id}, {"$set": cleaned}, upsert=True)
        self.db.sessions.update_one({"session_id": session_id}, {"$set": {"analysis": cleaned["analysis"], "updated_at": datetime.utcnow()}})

    def get_session(self, session_id: str) -> dict | None:
        if not self.enabled:
            return None
        doc = self.db.sessions.find_one({"session_id": session_id}, {"_id": 0})
        return sanitize_for_json(doc) if doc else None

    def list_sessions(self) -> list[dict]:
        if not self.enabled:
            return []
        cursor = self.db.sessions.find(
            {},
            {"_id": 0, "session_id": 1, "dataset_id": 1, "filename": 1, "row_count": 1, "created_at": 1},
        ).sort("created_at", -1)
        return [sanitize_for_json(doc) for doc in cursor]

    def get_dataset_rows(self, session_id: str) -> list[dict] | None:
        if not self.enabled:
            return None
        doc = self.db.datasets.find_one({"session_id": session_id}, {"_id": 0, "rows": 1})
        return doc["rows"] if doc else None


repository = MongoRepository()
