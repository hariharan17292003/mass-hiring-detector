from datetime import datetime


def calculate_score(article, detection):
    """
    Calculate confidence score for a hiring signal.
    Score Range: 0 - 100
    """

    score = 0
    reasons = []

    title = article["title"].lower()
    summary = article.get("summary", "").lower()
    company = article["company"].lower()

    # -------------------------------------------------
    # Keyword Score
    # -------------------------------------------------
    keyword_count = len(detection["matched_keywords"])

    if keyword_count >= 5:
        score += 35
    elif keyword_count >= 3:
        score += 25
    elif keyword_count >= 1:
        score += 15

    if keyword_count:
        reasons.append(f"{keyword_count} hiring keyword(s) detected")

    # -------------------------------------------------
    # Hiring Number Score
    # -------------------------------------------------
    if detection["hiring_numbers"]:

        highest = max(detection["hiring_numbers"])

        if highest >= 10000:
            score += 40

        elif highest >= 5000:
            score += 35

        elif highest >= 1000:
            score += 30

        elif highest >= 500:
            score += 20

        reasons.append(f"Hiring number detected: {highest}")

    else:
        score -= 15
        reasons.append("No significant hiring number found")

    # -------------------------------------------------
    # Company Name Present
    # -------------------------------------------------
    if company in title:
        score += 10
        reasons.append("Company name found in title")

    # -------------------------------------------------
    # Summary Available
    # -------------------------------------------------
    if summary:
        score += 10
        reasons.append("Article summary available")

    # -------------------------------------------------
    # Strong Hiring Phrases
    # -------------------------------------------------
    strong_phrases = [
        "plans to hire",
        "will hire",
        "hiring",
        "recruitment drive",
        "campus hiring",
        "job openings",
        "expanding workforce",
        "expansion"
    ]

    matches = 0

    text = title + " " + summary

    for phrase in strong_phrases:
        if phrase in text:
            matches += 1

    score += matches * 5

    if matches:
        reasons.append(f"{matches} strong hiring phrase(s) found")

    # -------------------------------------------------
    # Confidence Level
    # -------------------------------------------------
    score = max(0, min(score, 100))

    if score >= 80:
        confidence = "High"

    elif score >= 50:
        confidence = "Medium"

    else:
        confidence = "Low"

    return {
        "company": article["company"],
        "signal_type": "Mass Hiring",
        "confidence": confidence,
        "source": "Google News RSS",
        "source_url": article["link"],
        "matched_keywords": detection["matched_keywords"],
        "hiring_numbers": detection["hiring_numbers"],
        "signal_score": score,
        "detected_at": datetime.now().isoformat(),
        "reason": "; ".join(reasons)
    }