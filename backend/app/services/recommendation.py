"""
Recommendation Engine
Provides topic recommendations, project ideas, and related research suggestions
"""

import random


# Knowledge base for recommendations
TOPIC_KNOWLEDGE = {
    "machine learning": {
        "related": ["deep learning", "neural networks", "reinforcement learning", "transfer learning", "federated learning"],
        "projects": [
            "Predictive maintenance using ML on IoT sensor data",
            "Automated medical image classification system",
            "Real-time sentiment analysis for social media",
            "ML-based anomaly detection in network traffic",
            "Recommendation engine for e-learning platforms"
        ],
        "market_relevance": 95,
        "innovation_potential": 85
    },
    "deep learning": {
        "related": ["convolutional neural networks", "transformers", "generative adversarial networks", "attention mechanisms", "graph neural networks"],
        "projects": [
            "Image super-resolution using deep neural networks",
            "Deepfake detection system",
            "Neural machine translation system",
            "Deep learning for drug discovery",
            "Autonomous navigation using deep reinforcement learning"
        ],
        "market_relevance": 93,
        "innovation_potential": 90
    },
    "natural language processing": {
        "related": ["text mining", "sentiment analysis", "language models", "chatbots", "information extraction"],
        "projects": [
            "Multi-lingual document summarization tool",
            "AI-powered legal document analyzer",
            "Conversational AI for mental health support",
            "Fake news detection using NLP",
            "Automated resume screening system"
        ],
        "market_relevance": 92,
        "innovation_potential": 88
    },
    "computer vision": {
        "related": ["object detection", "image segmentation", "face recognition", "pose estimation", "visual SLAM"],
        "projects": [
            "Smart surveillance with action recognition",
            "AR-based interior design tool",
            "Automated quality inspection in manufacturing",
            "Real-time sign language translation",
            "Drone-based crop health monitoring"
        ],
        "market_relevance": 90,
        "innovation_potential": 87
    },
    "blockchain": {
        "related": ["smart contracts", "decentralized finance", "cryptocurrency", "distributed ledger", "consensus mechanisms"],
        "projects": [
            "Blockchain-based academic credential verification",
            "Decentralized supply chain tracking system",
            "NFT marketplace for digital art",
            "Blockchain voting system for elections",
            "DeFi lending protocol prototype"
        ],
        "market_relevance": 78,
        "innovation_potential": 82
    },
    "cybersecurity": {
        "related": ["intrusion detection", "malware analysis", "cryptography", "network security", "zero trust"],
        "projects": [
            "AI-powered intrusion detection system",
            "Phishing URL detection tool",
            "Ransomware behavior analysis framework",
            "Secure multi-party computation demo",
            "IoT device vulnerability scanner"
        ],
        "market_relevance": 94,
        "innovation_potential": 83
    },
    "internet of things": {
        "related": ["edge computing", "smart sensors", "embedded systems", "mqtt", "fog computing"],
        "projects": [
            "Smart agriculture monitoring system",
            "IoT-based elderly care solution",
            "Connected vehicle fleet management",
            "Smart energy meter with analytics dashboard",
            "Environmental monitoring sensor network"
        ],
        "market_relevance": 88,
        "innovation_potential": 80
    },
    "cloud computing": {
        "related": ["serverless", "microservices", "containerization", "kubernetes", "multi-cloud"],
        "projects": [
            "Auto-scaling microservices platform",
            "Cloud cost optimization tool",
            "Serverless data pipeline for analytics",
            "Multi-cloud deployment orchestrator",
            "Cloud-native CI/CD platform"
        ],
        "market_relevance": 91,
        "innovation_potential": 75
    },
    "quantum computing": {
        "related": ["quantum algorithms", "quantum cryptography", "quantum machine learning", "qubit", "quantum error correction"],
        "projects": [
            "Quantum algorithm simulator for education",
            "Quantum key distribution prototype",
            "Hybrid quantum-classical ML model",
            "Quantum computing benchmark suite",
            "Quantum random number generator"
        ],
        "market_relevance": 65,
        "innovation_potential": 98
    },
    "artificial intelligence": {
        "related": ["machine learning", "expert systems", "knowledge graphs", "autonomous systems", "explainable AI"],
        "projects": [
            "Explainable AI dashboard for model interpretability",
            "AI-powered personal finance advisor",
            "Knowledge graph construction from unstructured text",
            "AI ethics compliance checker",
            "Multi-agent system for resource allocation"
        ],
        "market_relevance": 96,
        "innovation_potential": 92
    },
}


class RecommendationEngine:
    def recommend(self, topic: str, analysis: dict) -> dict:
        """Generate recommendations using analysis context"""
        topic_lower = topic.lower().strip()

        # Find matching knowledge
        best_match = None
        best_score = 0
        for key in TOPIC_KNOWLEDGE:
            if key in topic_lower or topic_lower in key:
                score = len(set(key.split()) & set(topic_lower.split()))
                if score > best_score or (score == best_score and len(key) > len(best_match or "")):
                    best_match = key
                    best_score = score

        # Check analysis keywords for context-aware recommendations
        analysis_keywords = [k["keyword"] for k in analysis.get("keywords", [])[:50]]
        related_from_analysis = [
            kw for kw in analysis_keywords
            if topic_lower in kw or any(w in kw for w in topic_lower.split() if len(w) > 3)
        ][:10]

        if best_match and best_match in TOPIC_KNOWLEDGE:
            info = TOPIC_KNOWLEDGE[best_match]
            related = info["related"] + related_from_analysis[:5]
            related = list(dict.fromkeys(related))  # deduplicate

            return {
                "topic": topic,
                "matched_domain": best_match,
                "related_topics": related[:10],
                "suggested_projects": info["projects"],
                "market_relevance": info["market_relevance"],
                "innovation_potential": info["innovation_potential"],
                "suggested_papers": self._suggest_papers(topic, analysis),
                "research_gaps": self._find_gaps(topic, analysis),
            }
        else:
            return self.recommend_basic(topic)

    def recommend_basic(self, topic: str) -> dict:
        """Basic recommendations without analysis context"""
        topic_lower = topic.lower().strip()

        best_match = None
        for key in TOPIC_KNOWLEDGE:
            if any(w in topic_lower for w in key.split()):
                best_match = key
                break

        if best_match:
            info = TOPIC_KNOWLEDGE[best_match]
            return {
                "topic": topic,
                "matched_domain": best_match,
                "related_topics": info["related"],
                "suggested_projects": info["projects"],
                "market_relevance": info["market_relevance"],
                "innovation_potential": info["innovation_potential"],
                "suggested_papers": [],
                "research_gaps": [],
            }

        # Generic fallback
        all_topics = list(TOPIC_KNOWLEDGE.keys())
        return {
            "topic": topic,
            "matched_domain": "general research",
            "related_topics": random.sample(all_topics, min(5, len(all_topics))),
            "suggested_projects": [
                f"Literature review and trend analysis of {topic}",
                f"Comparative study of approaches in {topic}",
                f"Survey paper: State of the art in {topic}",
                f"Benchmark framework for {topic} methods",
                f"Open-source toolkit for {topic} research"
            ],
            "market_relevance": 50,
            "innovation_potential": 70,
            "suggested_papers": [],
            "research_gaps": [],
        }

    def _suggest_papers(self, topic, analysis):
        """Find relevant papers from analysis data"""
        keywords = analysis.get("keywords", [])
        topic_words = set(topic.lower().split())

        relevant = []
        for kw in keywords[:100]:
            kw_words = set(kw["keyword"].split())
            if topic_words & kw_words:
                relevant.append({
                    "keyword": kw["keyword"],
                    "frequency": kw["frequency"],
                    "year_range": f"{kw.get('first_year', '?')}-{kw.get('last_year', '?')}"
                })

        return relevant[:10]

    def _find_gaps(self, topic, analysis):
        """Identify potential research gaps"""
        growing = analysis.get("trends", {}).get("fastest_growing", [])
        declining = analysis.get("trends", {}).get("declining", [])

        gaps = []
        for item in growing[:5]:
            gaps.append({
                "area": item["keyword"],
                "opportunity": f"Growing at {item['growth_rate']}% - needs more research"
            })

        for item in declining[:3]:
            gaps.append({
                "area": item["keyword"],
                "opportunity": "Declining interest - potential for novel approach"
            })

        return gaps[:8]
