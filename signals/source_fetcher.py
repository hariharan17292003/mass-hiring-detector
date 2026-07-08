from signals.fetcher import fetch_news
from utils.helpers import remove_duplicates


def fetch_all_sources(company):
    """
    Fetch news from all available public sources.
    Currently uses Google News RSS.
    """

    articles = []

    # Google News RSS
    articles.extend(fetch_news(company))

    # Future sources:
    # articles.extend(fetch_press_releases(company))
    # articles.extend(fetch_careers(company))

    return remove_duplicates(articles)