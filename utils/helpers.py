def remove_duplicates(articles):
    """
    Remove duplicate articles based on title and URL.
    """

    seen = set()
    unique_articles = []

    for article in articles:

        key = (
            article["title"].strip().lower(),
            article["link"]
        )

        if key not in seen:
            seen.add(key)
            unique_articles.append(article)

    return unique_articles