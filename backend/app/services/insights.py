"""
AI Insights Engine
Generates smart summaries and predictions from analysis results
"""


class InsightsEngine:
    def generate(self, nlp_results: dict, trends: dict, categories: dict) -> dict:
        """Generate AI-powered insights from analysis data"""

        growing = trends.get("fastest_growing", [])
        declining = trends.get("declining", [])
        emerging = trends.get("emerging", [])
        heat_scores = trends.get("heat_scores", {})
        top_20 = trends.get("top_20", [])

        # Most promising research areas
        promising = []
        for item in growing[:5]:
            promising.append({
                "topic": item["keyword"],
                "reason": f"Growing at {item['growth_rate']}% with heat score {item['heat_score']}",
                "score": item["heat_score"]
            })

        # Fastest growing topics
        fastest = []
        for item in growing[:5]:
            fastest.append({
                "topic": item["keyword"],
                "growth_rate": item["growth_rate"],
                "recent_frequency": item["recent_freq"]
            })

        # Saturated topics
        saturated = []
        for item in declining[:5]:
            saturated.append({
                "topic": item["keyword"],
                "decline_rate": abs(item["growth_rate"]),
                "total_papers": item["total_freq"]
            })

        # Best project domains
        project_domains = []
        for item in (emerging[:3] + growing[:3]):
            kw = item["keyword"]
            if kw not in [p["topic"] for p in project_domains]:
                project_domains.append({
                    "topic": kw,
                    "reason": self._get_project_reason(item),
                    "difficulty": self._estimate_difficulty(item),
                    "impact": self._estimate_impact(item)
                })
        project_domains = project_domains[:5]

        # Predicted hot topics (next 3 years)
        predicted = []
        for item in emerging[:5]:
            predicted.append({
                "topic": item["keyword"],
                "confidence": min(round(item["heat_score"] / 100 * 0.9, 2), 0.95),
                "predicted_growth": f"+{min(int(item['growth_rate'] * 1.5), 300)}%",
                "rationale": f"Strong emergence pattern with momentum index {item['momentum']}"
            })

        # Category insights
        top_categories = sorted(categories.items(), key=lambda x: x[1], reverse=True)[:5] if categories else []

        # Research momentum index
        momentum_leaders = sorted(
            growing + emerging,
            key=lambda x: x.get("momentum", 0),
            reverse=True
        )[:10]

        # Summary statistics
        summary_text = self._generate_summary_text(top_20, growing, declining, emerging)

        return {
            "most_promising": promising,
            "fastest_growing": fastest,
            "saturated_topics": saturated,
            "best_project_domains": project_domains,
            "predicted_hot_topics": predicted,
            "top_categories": [{"category": k, "count": v} for k, v in top_categories],
            "momentum_leaders": [
                {"topic": m["keyword"], "momentum": m.get("momentum", 0), "heat": m["heat_score"]}
                for m in momentum_leaders
            ],
            "summary": summary_text,
            "key_findings": self._generate_key_findings(top_20, growing, declining, emerging),
        }

    def _get_project_reason(self, item):
        gr = item["growth_rate"]
        if gr > 100:
            return "Explosive growth - high demand for research"
        elif gr > 50:
            return "Rapidly expanding field with many open problems"
        elif gr > 20:
            return "Steadily growing with good publication potential"
        else:
            return "Emerging area with early-mover advantage"

    def _estimate_difficulty(self, item):
        freq = item["total_freq"]
        if freq > 100:
            return "Medium"
        elif freq > 30:
            return "Medium-High"
        else:
            return "High (cutting-edge)"

    def _estimate_impact(self, item):
        heat = item["heat_score"]
        if heat > 70:
            return "Very High"
        elif heat > 50:
            return "High"
        elif heat > 30:
            return "Medium"
        else:
            return "Moderate"

    def _generate_summary_text(self, top_20, growing, declining, emerging):
        parts = []

        if top_20:
            top3 = ", ".join(t["keyword"] for t in top_20[:3])
            parts.append(f"The most researched topics are {top3}.")

        if growing:
            g_top = growing[0]["keyword"]
            parts.append(f"The fastest growing research area is '{g_top}' with {growing[0]['growth_rate']}% growth.")

        if declining:
            d_top = declining[0]["keyword"]
            parts.append(f"Research interest in '{d_top}' appears to be declining.")

        if emerging:
            e_count = len(emerging)
            parts.append(f"{e_count} emerging topics have been identified in recent years.")

        return " ".join(parts)

    def _generate_key_findings(self, top_20, growing, declining, emerging):
        findings = []

        if len(top_20) >= 3:
            findings.append({
                "icon": "🔬",
                "title": "Research Landscape",
                "text": f"Top 3 most researched areas: {', '.join(t['keyword'] for t in top_20[:3])}"
            })

        if growing:
            findings.append({
                "icon": "📈",
                "title": "Growth Leaders",
                "text": f"{len(growing)} topics showing significant upward trends"
            })

        if declining:
            findings.append({
                "icon": "📉",
                "title": "Maturing Fields",
                "text": f"{len(declining)} topics showing signs of research saturation"
            })

        if emerging:
            findings.append({
                "icon": "🌟",
                "title": "Emerging Frontiers",
                "text": f"{len(emerging)} new research directions identified"
            })

        findings.append({
            "icon": "🎯",
            "title": "Recommendation",
            "text": f"Focus on emerging + growing topics for maximum research impact"
        })

        return findings
