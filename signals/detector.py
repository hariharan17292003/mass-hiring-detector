import re
from html import unescape


KEYWORDS = [
    "hiring",
    "hire",
    "hired",
    "recruitment",
    "recruiting",
    "expansion",
    "expand",
    "scale up",
    "scaling",
    "campus hiring",
    "campus drive",
    "engineering hiring",
    "job",
    "jobs",
    "vacancy",
    "vacancies",
    "career",
    "careers",
    "workforce",
    "employees",
    "talent"
]


def extract_numbers(text):

    numbers = []

    pattern = r"\b(\d[\d,]*)(k|K|\+)?\b"

    matches = re.findall(pattern, text)

    for value, suffix in matches:

        value = value.replace(",", "")

        try:

            number = int(value)

            if suffix and suffix.lower() == "k":
                number *= 1000

            if number >= 500:
                numbers.append(number)

        except ValueError:
            continue

    return sorted(set(numbers))


def detect_signal(article):

    summary = article.get("summary", "")

    # Remove HTML tags
    summary = re.sub(r"<.*?>", "", summary)

    summary = unescape(summary)

    text = (
        article["title"] +
        " " +
        summary
    ).lower()

    matched_keywords = []

    for keyword in KEYWORDS:

        if keyword.lower() in text:
            matched_keywords.append(keyword)

    hiring_numbers = extract_numbers(text)

    return {
        "matched_keywords": matched_keywords,
        "hiring_numbers": hiring_numbers
    }