import requests
from bs4 import BeautifulSoup


def extract_article_text(url):
    """
    Download and extract readable text from an article.
    """

    try:
        headers = {
            "User-Agent": (
                "Mozilla/5.0"
            )
        }

        response = requests.get(
            url,
            headers=headers,
            timeout=10
        )

        soup = BeautifulSoup(response.text, "lxml")

        paragraphs = soup.find_all("p")

        text = " ".join(
            p.get_text(" ", strip=True)
            for p in paragraphs
        )

        return text

    except Exception:
        return ""