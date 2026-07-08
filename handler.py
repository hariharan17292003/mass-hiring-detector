from fastapi import FastAPI, Query, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from datetime import datetime

from signals.source_fetcher import fetch_all_sources
from signals.detector import detect_signal
from signals.scorer import calculate_score

import json
import os
import logging

# ----------------------------
# Create required folders
# ----------------------------
os.makedirs("logs", exist_ok=True)
os.makedirs("output", exist_ok=True)

# ----------------------------
# Logging Configuration
# ----------------------------
logging.basicConfig(
    filename="logs/app.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

app = FastAPI(
    title="Mass Hiring Signal Detector",
    description="Detect large-scale hiring signals from public news sources",
    version="1.0.0"
)

# ----------------------------
# Static & Templates
# ----------------------------
app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")


# ----------------------------
# Home Page
# ----------------------------
@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html"
    )


# ----------------------------
# Health Check
# ----------------------------
@app.get("/health")
def health():
    return {
        "status": "OK"
    }


# ----------------------------
# Hiring Signal API
# ----------------------------
@app.get("/signals")
def get_signals(
    company: str = Query(..., description="Company Name"),
    keyword: str = Query(
        default=None,
        description="Optional keyword like hiring, recruitment, expansion"
    )
):

    try:

        articles = fetch_all_sources(company)

        logging.info(f"Searching company: {company}")
        logging.info(f"Articles found: {len(articles)}")

        print("=" * 60)
        print(f"Searching Company : {company}")
        print(f"Articles Found    : {len(articles)}")
        print("=" * 60)

        results = []

        for article in articles:

            detection = detect_signal(article)

            if (
                not detection["matched_keywords"]
                and not detection["hiring_numbers"]
            ):
                continue

            if keyword:

                text = (
                    article["title"] + " " +
                    article.get("summary", "")
                ).lower()

                if keyword.lower() not in text:
                    continue

            record = calculate_score(article, detection)

            results.append(record)

        # Highest confidence first
        results.sort(
            key=lambda x: x["signal_score"],
            reverse=True
        )

        logging.info(f"Signals detected: {len(results)}")

        output_file = os.path.join(
            "output",
            "signals.json"
        )

        with open(output_file, "w", encoding="utf-8") as file:
            json.dump(results, file, indent=4)

        return {
            "status": "success",
            "company": company,
            "search_keyword": keyword if keyword else "All",
            "total_articles": len(articles),
            "signals_detected": len(results),
            "generated_at": datetime.now().isoformat(),
            "signals": results
        }

    except Exception as e:

        logging.error(str(e))

        return {
            "status": "error",
            "message": str(e)
        }