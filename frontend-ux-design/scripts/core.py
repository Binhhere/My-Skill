#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Device-aware BM25 search for the Frontend UX Design skill."""

import csv
import re
from collections import defaultdict
from math import log
from pathlib import Path

DATA_DIR = Path(__file__).parent.parent / "data"
MAX_RESULTS = 3
DEVICE_CHOICES = ["all", "desktop", "handheld"]

CSV_CONFIG = {
    "style": {
        "files": ["common/styles.csv"],
        "surface": "common",
        "search_cols": ["Style Category", "Keywords", "Best For", "Type", "AI Prompt Keywords"],
        "output_cols": ["Style Category", "Type", "Keywords", "Primary Colors", "Effects & Animation", "Best For", "Performance", "Accessibility", "Framework Compatibility", "Complexity", "AI Prompt Keywords", "CSS/Technical Keywords", "Implementation Checklist", "Design System Variables"],
    },
    "color": {
        "files": ["common/colors.csv"],
        "surface": "common",
        "search_cols": ["Product Type", "Notes"],
        "output_cols": ["Product Type", "Primary (Hex)", "Secondary (Hex)", "CTA (Hex)", "Background (Hex)", "Text (Hex)", "Notes"],
    },
    "chart": {
        "files": ["common/charts.csv"],
        "surface": "common",
        "search_cols": ["Data Type", "Keywords", "Best Chart Type", "Accessibility Notes"],
        "output_cols": ["Data Type", "Keywords", "Best Chart Type", "Secondary Options", "Color Guidance", "Accessibility Notes", "Library Recommendation", "Interactive Level"],
    },
    "landing": {
        "files": ["desktop/landing.csv"],
        "surface": "desktop",
        "search_cols": ["Pattern Name", "Keywords", "Conversion Optimization", "Section Order"],
        "output_cols": ["Pattern Name", "Keywords", "Section Order", "Primary CTA Placement", "Color Strategy", "Conversion Optimization"],
    },
    "product": {
        "files": ["common/products.csv"],
        "surface": "common",
        "search_cols": ["Product Type", "Keywords", "Primary Style Recommendation", "Key Considerations"],
        "output_cols": ["Product Type", "Keywords", "Primary Style Recommendation", "Secondary Styles", "Landing Page Pattern", "Dashboard Style (if applicable)", "Color Palette Focus"],
    },
    "ux": {
        "files_by_device": {
            "common": ["common/ux-guidelines.csv"],
            "desktop": ["desktop/ux-guidelines.csv"],
            "handheld": ["handheld/ux-guidelines.csv"],
        },
        "surface": "adaptive",
        "search_cols": ["Category", "Issue", "Description", "Platform"],
        "output_cols": ["Category", "Issue", "Platform", "Description", "Do", "Don't", "Code Example Good", "Code Example Bad", "Severity"],
    },
    "typography": {
        "files": ["common/typography.csv"],
        "surface": "common",
        "search_cols": ["Font Pairing Name", "Category", "Mood/Style Keywords", "Best For", "Heading Font", "Body Font"],
        "output_cols": ["Font Pairing Name", "Category", "Heading Font", "Body Font", "Mood/Style Keywords", "Best For", "Google Fonts URL", "CSS Import", "Tailwind Config", "Notes"],
    },
    "icons": {
        "files": ["common/icons.csv"],
        "surface": "common",
        "search_cols": ["Category", "Icon Name", "Keywords", "Best For"],
        "output_cols": ["Category", "Icon Name", "Keywords", "Library", "Import Code", "Usage", "Best For", "Style"],
    },
    "react": {
        "files": ["desktop/react-performance.csv"],
        "surface": "desktop",
        "search_cols": ["Category", "Issue", "Keywords", "Description"],
        "output_cols": ["Category", "Issue", "Platform", "Description", "Do", "Don't", "Code Example Good", "Code Example Bad", "Severity"],
    },
    "web": {
        "files": ["desktop/web-interface.csv"],
        "surface": "desktop",
        "search_cols": ["Category", "Issue", "Keywords", "Description"],
        "output_cols": ["Category", "Issue", "Platform", "Description", "Do", "Don't", "Code Example Good", "Code Example Bad", "Severity"],
    },
}

STACK_CONFIG = {
    "html-tailwind": {"file": "stacks/desktop/html-tailwind.csv", "device": "desktop"},
    "react": {"file": "stacks/desktop/react.csv", "device": "desktop"},
    "nextjs": {"file": "stacks/desktop/nextjs.csv", "device": "desktop"},
    "astro": {"file": "stacks/desktop/astro.csv", "device": "desktop"},
    "vue": {"file": "stacks/desktop/vue.csv", "device": "desktop"},
    "nuxtjs": {"file": "stacks/desktop/nuxtjs.csv", "device": "desktop"},
    "nuxt-ui": {"file": "stacks/desktop/nuxt-ui.csv", "device": "desktop"},
    "svelte": {"file": "stacks/desktop/svelte.csv", "device": "desktop"},
    "shadcn": {"file": "stacks/desktop/shadcn.csv", "device": "desktop"},
    "swiftui": {"file": "stacks/handheld/swiftui.csv", "device": "handheld"},
    "react-native": {"file": "stacks/handheld/react-native.csv", "device": "handheld"},
    "flutter": {"file": "stacks/handheld/flutter.csv", "device": "handheld"},
    "jetpack-compose": {"file": "stacks/handheld/jetpack-compose.csv", "device": "handheld"},
}

_STACK_COLS = {
    "search_cols": ["Category", "Guideline", "Description", "Do", "Don't"],
    "output_cols": ["Category", "Guideline", "Description", "Do", "Don't", "Code Good", "Code Bad", "Severity", "Docs URL"],
}

AVAILABLE_STACKS = list(STACK_CONFIG.keys())


class BM25:
    """Small dependency-free BM25 implementation."""

    def __init__(self, k1=1.5, b=0.75):
        self.k1 = k1
        self.b = b
        self.corpus = []
        self.doc_lengths = []
        self.avgdl = 0
        self.idf = {}
        self.doc_freqs = defaultdict(int)
        self.N = 0

    @staticmethod
    def tokenize(text):
        text = re.sub(r"[^\w\s]", " ", str(text).lower())
        return [word for word in text.split() if len(word) > 2]

    def fit(self, documents):
        self.corpus = [self.tokenize(doc) for doc in documents]
        self.N = len(self.corpus)
        if not self.N:
            return
        self.doc_lengths = [len(doc) for doc in self.corpus]
        self.avgdl = sum(self.doc_lengths) / self.N
        for doc in self.corpus:
            for word in set(doc):
                self.doc_freqs[word] += 1
        for word, frequency in self.doc_freqs.items():
            self.idf[word] = log((self.N - frequency + 0.5) / (frequency + 0.5) + 1)

    def score(self, query):
        query_tokens = self.tokenize(query)
        scores = []
        for index, doc in enumerate(self.corpus):
            score = 0.0
            term_frequencies = defaultdict(int)
            for word in doc:
                term_frequencies[word] += 1
            for token in query_tokens:
                if token not in self.idf:
                    continue
                tf = term_frequencies[token]
                numerator = tf * (self.k1 + 1)
                denominator = tf + self.k1 * (1 - self.b + self.b * len(doc) / self.avgdl)
                score += self.idf[token] * numerator / denominator
            scores.append((index, score))
        return sorted(scores, key=lambda item: item[1], reverse=True)


def _load_csv(path):
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def _resolve_domain_files(config, device):
    if "files_by_device" not in config:
        return [DATA_DIR / item for item in config["files"]]
    mapping = config["files_by_device"]
    files = list(mapping.get("common", []))
    if device == "desktop":
        files.extend(mapping.get("desktop", []))
    elif device == "handheld":
        files.extend(mapping.get("handheld", []))
    else:
        files.extend(mapping.get("desktop", []))
        files.extend(mapping.get("handheld", []))
    return [DATA_DIR / item for item in files]


def _search_files(paths, search_cols, output_cols, query, max_results):
    rows = []
    for path in paths:
        if not path.exists():
            continue
        for row in _load_csv(path):
            enriched = dict(row)
            enriched["_source_file"] = str(path.relative_to(DATA_DIR))
            rows.append(enriched)
    if not rows:
        return []

    documents = [" ".join(str(row.get(column, "")) for column in search_cols) for row in rows]
    index = BM25()
    index.fit(documents)
    ranked = index.score(query)

    results = []
    for row_index, score in ranked:
        if score <= 0:
            continue
        row = rows[row_index]
        result = {column: row.get(column, "") for column in output_cols if column in row}
        result["Source Scope"] = row.get("_source_file", "")
        results.append(result)
        if len(results) >= max_results:
            break
    return results


def detect_domain(query):
    query_lower = query.lower()
    domain_keywords = {
        "color": ["color", "palette", "hex", "rgb"],
        "chart": ["chart", "graph", "visualization", "trend", "bar", "pie", "scatter", "heatmap", "funnel"],
        "landing": ["landing", "homepage", "hero", "testimonial", "pricing section", "marketing page"],
        "product": ["saas", "ecommerce", "e-commerce", "fintech", "healthcare", "gaming", "portfolio", "crypto", "dashboard"],
        "style": ["style", "design", "minimalism", "glassmorphism", "neumorphism", "brutalism", "dark mode", "flat", "aurora", "tailwind"],
        "ux": ["ux", "usability", "accessibility", "wcag", "touch", "scroll", "animation", "keyboard", "navigation", "mobile", "tablet", "gesture", "safe area"],
        "typography": ["font", "typography", "heading", "serif", "sans"],
        "icons": ["icon", "icons", "lucide", "heroicons", "symbol", "glyph", "pictogram", "svg"],
        "react": ["react", "next.js", "nextjs", "suspense", "memo", "usecallback", "useeffect", "rerender", "bundle", "waterfall", "server component"],
        "web": ["aria", "focus", "outline", "semantic html", "virtualize", "preconnect", "web form"],
    }
    scores = {domain: sum(1 for keyword in keywords if keyword in query_lower) for domain, keywords in domain_keywords.items()}
    best = max(scores, key=scores.get)
    return best if scores[best] > 0 else "style"


def search(query, domain=None, max_results=MAX_RESULTS, device="all"):
    """Search a design domain, including common knowledge plus the selected device layer."""
    if device not in DEVICE_CHOICES:
        return {"error": f"Unknown device: {device}. Available: {', '.join(DEVICE_CHOICES)}"}
    domain = domain or detect_domain(query)
    config = CSV_CONFIG.get(domain)
    if not config:
        return {"error": f"Unknown domain: {domain}. Available: {', '.join(CSV_CONFIG)}"}

    paths = _resolve_domain_files(config, device)
    missing = [str(path) for path in paths if not path.exists()]
    if len(missing) == len(paths):
        return {"error": f"No data files found for domain {domain}", "missing": missing}

    results = _search_files(paths, config["search_cols"], config["output_cols"], query, max_results)
    response = {
        "domain": domain,
        "device": device,
        "surface": config.get("surface", "common"),
        "query": query,
        "files": [str(path.relative_to(DATA_DIR)) for path in paths if path.exists()],
        "count": len(results),
        "results": results,
    }
    if config.get("surface") in {"desktop", "handheld"} and device not in {"all", config["surface"]}:
        response["note"] = f"The {domain} domain is primarily {config['surface']}-oriented; apply it only where the task actually overlaps."
    return response


def search_stack(query, stack, max_results=MAX_RESULTS, device="all"):
    """Search stack-specific implementation guidance and report its device family."""
    if stack not in STACK_CONFIG:
        return {"error": f"Unknown stack: {stack}. Available: {', '.join(AVAILABLE_STACKS)}"}
    if device not in DEVICE_CHOICES:
        return {"error": f"Unknown device: {device}. Available: {', '.join(DEVICE_CHOICES)}"}

    config = STACK_CONFIG[stack]
    path = DATA_DIR / config["file"]
    if not path.exists():
        return {"error": f"Stack file not found: {path}", "stack": stack}

    results = _search_files([path], _STACK_COLS["search_cols"], _STACK_COLS["output_cols"], query, max_results)
    response = {
        "domain": "stack",
        "stack": stack,
        "stack_device": config["device"],
        "device": device,
        "query": query,
        "files": [config["file"]],
        "count": len(results),
        "results": results,
    }
    if device not in {"all", config["device"]}:
        response["note"] = f"{stack} is classified as a {config['device']} stack in this skill."
    return response
