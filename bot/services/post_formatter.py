def format_post(news_items: list) -> str:
    """
    news_items: список словарей с ключами title, date, time, place, description, link, cta
    """
    parts = []
    for item in news_items:
        post = (
            f"📌 {item.get('title', 'Без названия')}\n"
            f"📅 {item.get('date', '')} {item.get('time', '')}\n"
            f"📍 {item.get('place', '')}\n\n"
            f"{item.get('description', '')}\n\n"
            f"🔗 {item.get('link', '')}\n\n"
            f"{item.get('cta', '')}\n"
        )
        parts.append(post)
    
    full_text = "\n".join(parts)
    full_text += "\n#новости #колледж"
    return full_text