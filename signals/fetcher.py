import feedparser
from urllib.parse import quote


def fetch_news(company):

    # Better search query
    search_query = (
        f'"{company}" hiring OR recruitment OR expansion '
        f'OR jobs OR "campus hiring"'
    )

    query = quote(search_query)

    rss_url = (
        f"https://news.google.com/rss/search?q={query}&hl=en-IN&gl=IN&ceid=IN:en"
    )

    feed = feedparser.parse(rss_url)

    articles = []

    for entry in feed.entries:

        articles.append({
            "company": company,
            "title": entry.get("title", ""),
            "summary": entry.get("summary", ""),
            "link": entry.get("link", ""),
            "published": entry.get("published", "")
        })

    return articles