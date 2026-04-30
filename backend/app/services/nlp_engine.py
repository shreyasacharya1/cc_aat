"""
NLP Analysis Engine
Handles keyword extraction, TF-IDF, topic clustering, co-occurrence analysis
"""

import re
import math
from collections import Counter, defaultdict
from sklearn.feature_extraction.text import TfidfVectorizer, CountVectorizer
from sklearn.cluster import KMeans
import numpy as np


# Extended stopwords list
STOPWORDS = set("""
a about above after again against all am an and any are aren't as at be because been before
being below between both but by can't cannot could couldn't did didn't do does doesn't doing
don't down during each few for from further get got had hadn't has hasn't have haven't having
he he'd he'll he's her here here's hers herself him himself his how how's i i'd i'll i'm i've
if in into is isn't it it's its itself let's me more most mustn't my myself no nor not of off
on once only or other ought our ours ourselves out over own same shan't she she'd she'll she's
should shouldn't so some such than that that's the their theirs them themselves then there
there's these they they'd they'll they're they've this those through to too under until up
very was wasn't we we'd we'll we're we've were weren't what what's when when's where where's
which while who who's whom why why's will with won't would wouldn't you you'd you'll you're
you've your yours yourself yourselves also using used use new based one two three may well
however thus hence therefore moreover furthermore although yet still even within without
without since including like via et al de la le les des un une du il cf eg ie vs per
paper propose proposed method approach present results show study work model data set
problem system performance analysis propose show demonstrate achieve evaluate compare
develop review introduce describe discuss consider investigate explore examine address
paper papers method methods approach approaches result results model models system systems
analysis work propose proposed based using used use new present study problem
abstract introduction conclusion related future experimental experiment experiments
section figure table algorithm approach proposed propose present results shows shown
demonstrate demonstrated achieve achieved evaluate evaluated compare compared
develop developed review reviewed introduce introduced describe described
discuss discussed consider considered investigate investigated explore explored
examine examined address addressed provide provided obtain obtained
""".split())


def clean_text(text):
    """Clean and normalize text for NLP processing"""
    text = str(text).lower()
    text = re.sub(r'[^a-z\s]', ' ', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text


def extract_keywords(text, n=3):
    """Extract meaningful n-grams as keywords"""
    words = text.split()
    words = [w for w in words if w not in STOPWORDS and len(w) > 2]

    keywords = []
    # Unigrams
    keywords.extend(words)

    # Bigrams
    for i in range(len(words) - 1):
        bigram = f"{words[i]} {words[i+1]}"
        keywords.append(bigram)

    # Trigrams
    for i in range(len(words) - 2):
        trigram = f"{words[i]} {words[i+1]} {words[i+2]}"
        keywords.append(trigram)

    return keywords


class NLPEngine:
    def __init__(self):
        self.vectorizer = None

    def analyze(self, texts: list, years: list) -> dict:
        """Full NLP analysis pipeline"""
        cleaned = [clean_text(t) for t in texts]

        # TF-IDF Analysis
        tfidf_results = self._tfidf_analysis(cleaned)

        # Keyword frequency extraction
        keyword_freq = Counter()
        keyword_by_year = defaultdict(lambda: defaultdict(int))
        keyword_years = defaultdict(list)

        for text, year in zip(cleaned, years):
            words = text.split()
            words = [w for w in words if w not in STOPWORDS and len(w) > 2]

            # Count unigrams
            for w in words:
                keyword_freq[w] += 1
                keyword_by_year[w][year] += 1
                keyword_years[w].append(year)

            # Count important bigrams
            for i in range(len(words) - 1):
                bg = f"{words[i]} {words[i+1]}"
                keyword_freq[bg] += 1
                keyword_by_year[bg][year] += 1
                keyword_years[bg].append(year)

        # Co-occurrence matrix for network graph
        co_occurrence = self._compute_co_occurrence(cleaned)

        # Build ranked keyword list with metadata
        top_keywords = keyword_freq.most_common(200)
        keywords_ranked = []
        all_years = [y for y in years if y > 0]
        max_year = max(all_years) if all_years else 2024
        min_year = min(all_years) if all_years else 2014

        for kw, freq in top_keywords:
            if freq < 3:
                continue
            yrs = keyword_years.get(kw, [])
            yrs = [y for y in yrs if y > 0]
            if not yrs:
                continue

            first_year = min(yrs)
            last_year = max(yrs)

            # Growth calculation
            recent_years = [y for y in yrs if y >= max_year - 2]
            older_years = [y for y in yrs if y < max_year - 2]
            recent_count = len(recent_years)
            older_count = max(len(older_years), 1)
            growth_pct = round(((recent_count - older_count) / older_count) * 100, 1)

            # Yearly breakdown
            yearly = {}
            for y in range(min_year, max_year + 1):
                yearly[str(y)] = keyword_by_year[kw].get(y, 0)

            keywords_ranked.append({
                "keyword": kw,
                "frequency": freq,
                "first_year": first_year,
                "last_year": last_year,
                "growth_pct": growth_pct,
                "yearly": yearly,
                "tfidf_score": round(tfidf_results.get(kw, 0), 4),
            })

        # Word cloud data
        word_cloud_data = [
            {"text": kw, "value": freq}
            for kw, freq in keyword_freq.most_common(150)
            if freq >= 3 and len(kw) > 2
        ]

        # Heatmap data - top 20 keywords x years
        heatmap_keywords = [k["keyword"] for k in keywords_ranked[:20]]
        heatmap_data = []
        for kw in heatmap_keywords:
            for y in range(min_year, max_year + 1):
                count = keyword_by_year[kw].get(y, 0)
                if count > 0:
                    heatmap_data.append({
                        "keyword": kw,
                        "year": y,
                        "count": count
                    })

        # Serialize keyword_by_year for JSON
        kw_by_year_serialized = {}
        for kw in [k["keyword"] for k in keywords_ranked[:50]]:
            kw_by_year_serialized[kw] = {
                str(y): keyword_by_year[kw].get(y, 0)
                for y in range(min_year, max_year + 1)
            }

        return {
            "keyword_freq": dict(keyword_freq.most_common(200)),
            "keywords_ranked": keywords_ranked,
            "keyword_by_year": kw_by_year_serialized,
            "tfidf_top": tfidf_results,
            "co_occurrence": co_occurrence,
            "word_cloud_data": word_cloud_data,
            "heatmap_data": heatmap_data,
        }

    def _tfidf_analysis(self, texts: list) -> dict:
        """Compute TF-IDF scores for terms"""
        try:
            vectorizer = TfidfVectorizer(
                max_features=500,
                stop_words='english',
                ngram_range=(1, 2),
                min_df=3,
                max_df=0.8
            )
            tfidf_matrix = vectorizer.fit_transform(texts)
            feature_names = vectorizer.get_feature_names_out()

            # Average TF-IDF score per term
            avg_scores = tfidf_matrix.mean(axis=0).A1
            scores = {feature_names[i]: round(float(avg_scores[i]), 6) for i in range(len(feature_names))}

            # Sort by score
            scores = dict(sorted(scores.items(), key=lambda x: x[1], reverse=True)[:100])
            return scores
        except Exception:
            return {}

    def _compute_co_occurrence(self, texts: list, top_n=30) -> list:
        """Compute keyword co-occurrence for network graph"""
        # Get top keywords
        all_words = Counter()
        for text in texts:
            words = text.split()
            words = [w for w in words if w not in STOPWORDS and len(w) > 3]
            all_words.update(set(words))

        top_words = [w for w, _ in all_words.most_common(top_n)]
        top_set = set(top_words)

        # Co-occurrence
        co_matrix = defaultdict(int)
        for text in texts:
            words = text.split()
            present = [w for w in set(words) if w in top_set]
            for i, w1 in enumerate(present):
                for w2 in present[i+1:]:
                    pair = tuple(sorted([w1, w2]))
                    co_matrix[pair] += 1

        # Build edge list
        edges = []
        for (w1, w2), count in sorted(co_matrix.items(), key=lambda x: x[1], reverse=True)[:80]:
            if count >= 3:
                edges.append({"source": w1, "target": w2, "weight": count})

        return edges

    def build_keyword_network(self, co_occurrence: list) -> dict:
        """Build network graph data from co-occurrence edges"""
        nodes = set()
        for edge in co_occurrence:
            nodes.add(edge["source"])
            nodes.add(edge["target"])

        # Calculate node sizes based on edge connections
        node_weights = Counter()
        for edge in co_occurrence:
            node_weights[edge["source"]] += edge["weight"]
            node_weights[edge["target"]] += edge["weight"]

        max_weight = max(node_weights.values()) if node_weights else 1

        node_list = [
            {
                "id": n,
                "label": n,
                "size": round(10 + (node_weights.get(n, 0) / max_weight) * 40, 1)
            }
            for n in nodes
        ]

        return {
            "nodes": node_list,
            "edges": co_occurrence
        }
