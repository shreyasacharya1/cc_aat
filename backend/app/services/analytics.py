"""
Trend Analytics Engine
Computes trending, declining, and emerging topic metrics
"""

from collections import defaultdict
import numpy as np


class TrendAnalytics:
    def compute_trends(self, keyword_freq: dict, keyword_by_year: dict, years: list) -> dict:
        """Compute comprehensive trend analytics"""
        all_years = sorted(set(y for y in years if y > 0))
        if len(all_years) < 2:
            return self._empty_trends()

        max_year = max(all_years)
        min_year = min(all_years)

        # Top 20 trending keywords (by frequency)
        top_20 = sorted(keyword_freq.items(), key=lambda x: x[1], reverse=True)[:20]

        # Compute growth metrics for each keyword
        growing = []
        declining = []
        emerging = []
        heat_scores = {}

        for kw, yearly_data in keyword_by_year.items():
            if isinstance(yearly_data, dict):
                vals = {int(k): v for k, v in yearly_data.items()}
            else:
                continue

            total = sum(vals.values())
            if total < 2:
                continue

            # Recent vs older comparison
            recent = sum(v for y, v in vals.items() if y >= max_year - 2)
            older = sum(v for y, v in vals.items() if y < max_year - 2)

            if older > 0:
                growth_rate = ((recent - older) / older) * 100
            elif recent > 0:
                growth_rate = 100.0
            else:
                growth_rate = 0

            # Heat score: combination of frequency, recency, and growth
            recency_score = recent / max(total, 1)
            frequency_score = min(total / 100, 1.0)
            growth_score = min(max(growth_rate, -100), 200) / 200

            heat = round((recency_score * 0.4 + frequency_score * 0.3 + growth_score * 0.3) * 100, 1)
            heat_scores[kw] = heat

            # Momentum index
            yearly_values = [vals.get(y, 0) for y in range(max_year - 4, max_year + 1)]
            if len(yearly_values) >= 2:
                momentum = sum(yearly_values[i] - yearly_values[i-1] for i in range(1, len(yearly_values)))
            else:
                momentum = 0

            entry = {
                "keyword": kw,
                "total_freq": total,
                "recent_freq": recent,
                "growth_rate": round(growth_rate, 1),
                "heat_score": heat,
                "momentum": momentum,
            }

            if growth_rate > 10:
                growing.append(entry)
            elif growth_rate < -10:
                declining.append(entry)

            # Emerging: appeared mostly in last 2 years
            if recency_score > 0.5 and total >= 2:
                emerging.append(entry)

        growing.sort(key=lambda x: x["growth_rate"], reverse=True)
        declining.sort(key=lambda x: x["growth_rate"])
        emerging.sort(key=lambda x: x["heat_score"], reverse=True)

        # Keyword frequency by year (for line chart)
        freq_by_year = defaultdict(int)
        for y in years:
            if y > 0:
                freq_by_year[y] += 1

        yearly_paper_counts = [
            {"year": y, "count": freq_by_year.get(y, 0)}
            for y in range(min_year, max_year + 1)
        ]

        # Top keywords over time (for line chart)
        top_kw_over_time = {}
        for kw, _ in top_20[:10]:
            if kw in keyword_by_year:
                yearly = keyword_by_year[kw]
                if isinstance(yearly, dict):
                    top_kw_over_time[kw] = {
                        str(y): yearly.get(str(y), yearly.get(y, 0))
                        for y in range(min_year, max_year + 1)
                    }

        return {
            "top_20": [{"keyword": k, "frequency": v} for k, v in top_20],
            "fastest_growing": growing[:15],
            "declining": declining[:15],
            "emerging": emerging[:15],
            "heat_scores": dict(sorted(heat_scores.items(), key=lambda x: x[1], reverse=True)[:30]),
            "yearly_paper_counts": yearly_paper_counts,
            "top_keywords_over_time": top_kw_over_time,
            "year_range": [min_year, max_year],
        }

    def _empty_trends(self):
        return {
            "top_20": [],
            "fastest_growing": [],
            "declining": [],
            "emerging": [],
            "heat_scores": {},
            "yearly_paper_counts": [],
            "top_keywords_over_time": {},
            "year_range": [2020, 2024],
        }
