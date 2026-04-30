import pandas as pd

from app.services.analytics import TrendAnalytics
from app.services.insights import InsightsEngine
from app.services.nlp_engine import NLPEngine


class AnalysisPipeline:
    def __init__(self):
        self.nlp_engine = NLPEngine()
        self.trend_analytics = TrendAnalytics()
        self.insights_engine = InsightsEngine()

    def run(self, df: pd.DataFrame) -> dict:
        df = df.copy()
        df.columns = [c.strip().lower() for c in df.columns]

        col_map = self._map_columns(df)

        if "year" in col_map:
            year_col = col_map["year"]
            if df[year_col].dtype == "object":
                try:
                    df["_year"] = pd.to_datetime(df[year_col], errors="coerce").dt.year
                except Exception:
                    df["_year"] = pd.to_numeric(df[year_col].astype(str).str[:4], errors="coerce")
            else:
                df["_year"] = df[year_col]
            df["_year"] = df["_year"].fillna(0).astype(int)
        else:
            df["_year"] = 2020

        title_col = col_map.get("title", df.columns[0])
        abstract_col = col_map.get("abstract")
        category_col = col_map.get("category")

        texts = df[title_col].fillna("").astype(str)
        if abstract_col and abstract_col in df.columns:
            texts = texts + " " + df[abstract_col].fillna("").astype(str)

        max_rows = 5000
        if len(df) > max_rows:
            df_sample = df.sample(n=max_rows, random_state=42).copy()
            texts_sample = texts.loc[df_sample.index]
        else:
            df_sample = df.copy()
            texts_sample = texts

        nlp_results = self.nlp_engine.analyze(texts_sample.tolist(), df_sample["_year"].tolist())

        categories = {}
        if category_col and category_col in df.columns:
            cat_counts = df[category_col].value_counts().head(20)
            categories = {str(k): int(v) for k, v in cat_counts.items()}

        trends = self.trend_analytics.compute_trends(
            nlp_results["keyword_freq"],
            nlp_results["keyword_by_year"],
            df_sample["_year"].tolist(),
        )
        insights = self.insights_engine.generate(nlp_results, trends, categories)
        network = self.nlp_engine.build_keyword_network(nlp_results["co_occurrence"])

        year_range = [int(df["_year"].min()), int(df["_year"].max())]
        if year_range[0] == 0:
            year_range[0] = year_range[1] - 10

        return {
            "summary": {
                "total_papers": len(df),
                "analyzed_papers": len(df_sample),
                "year_range": year_range,
                "unique_categories": len(categories),
                "total_keywords_extracted": len(nlp_results["keyword_freq"]),
            },
            "keywords": nlp_results["keywords_ranked"],
            "keyword_by_year": nlp_results["keyword_by_year"],
            "tfidf_scores": nlp_results["tfidf_top"],
            "categories": categories,
            "trends": trends,
            "insights": insights,
            "network": network,
            "word_cloud": nlp_results["word_cloud_data"],
            "heatmap": nlp_results["heatmap_data"],
        }

    def _map_columns(self, df: pd.DataFrame) -> dict:
        col_map = {}
        for col in df.columns:
            if col in ["title", "paper_title", "paper title"]:
                col_map["title"] = col
            elif col in ["summary", "abstract", "description"]:
                col_map["abstract"] = col
            elif col in ["published", "year", "pub_year", "publication_year", "date"]:
                col_map["year"] = col
            elif col in ["primary_category", "category", "categories", "subject", "field", "domain"]:
                col_map["category"] = col

        self._find_column(df, col_map, "title", ["title"])
        self._find_column(df, col_map, "abstract", ["abstract", "summary", "description"])
        self._find_column(df, col_map, "year", ["year", "date", "publish"])
        self._find_column(df, col_map, "category", ["category", "categories", "subject", "field", "domain"])
        return col_map

    @staticmethod
    def _find_column(df: pd.DataFrame, col_map: dict, target: str, needles: list[str]) -> None:
        if target in col_map:
            return
        for col in df.columns:
            if any(needle in col for needle in needles):
                col_map[target] = col
                return


analysis_pipeline = AnalysisPipeline()
