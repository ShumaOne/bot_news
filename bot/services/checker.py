import re
from datetime import datetime

def check_news_item(raw_text: str, title: str = "", date_str: str = "", place: str = "", source_link: str = ""):
    """
    Возвращает (status, list_of_remarks)
    status: 'ready', 'needs_fix', 'rejected'
    """
    remarks = []
    if date_str:
        try:
            event_date = datetime.strptime(date_str, "%d.%m.%Y")  # пример формата
            if event_date < datetime.now() and "итог" not in title.lower():
                remarks.append("Событие в прошлом, если это не итоги – отклонить.")
        except:
            remarks.append("Неверный формат даты.")
    required_fields = [title, date_str, place, source_link]
    if not all(required_fields[:2]):  # хотя бы заголовок и дата
        remarks.append("Не хватает ключевых данных: заголовок и/или дата.")
    keywords = ["студент", "абитуриент", "преподаватель", "проект", "хакатон"]
    if not any(kw in raw_text.lower() for kw in keywords):
        remarks.append("Неясна целевая аудитория, добавьте релевантные ключевые слова.")
    rude_words = ["жесть", "круто", "офигенно"]
    if any(w in raw_text.lower() for w in rude_words):
        remarks.append("Текст содержит неформальную лексику, перепишите в деловом стиле.")
    if re.search(r'[A-ZА-Я]{3,}', raw_text):  # больше 3 заглавных подряд
        remarks.append("Обнаружен КАПС, уберите.")
    if len(re.findall(r'[^\w\s]', raw_text)) > len(raw_text)*0.1:  # эвристика
        remarks.append("Слишком много спецсимволов/эмодзи.")
    if len(raw_text) < 500:
        remarks.append("Слишком короткий текст (менее 500 символов), добавьте подробностей.")
    elif len(raw_text) > 1200:
        remarks.append("Текст слишком длинный (более 1200 символов), сократите.")
    if re.search(r'\+?\d{10,}', raw_text) or re.search(r'\b\d{3}-\d{2}-\d{2}\b', raw_text):
        remarks.append("Возможно наличие персональных данных (телефон, паспорт). Удалите или замаскируйте.")
    if source_link and not source_link.startswith("http"):
        remarks.append("Некорректная ссылка на источник.")
    if "анонс" in title.lower() or "приглашаем" in raw_text.lower():
        if not any(word in raw_text.lower() for word in ["регистрируйтесь", "приходите", "переходите"]):
            remarks.append("Для анонса не хватает призыва к действию.")
    critical_issues = [r for r in remarks if "отклонить" in r.lower() or "персональных" in r.lower()]
    if critical_issues:
        status = "rejected"
    elif remarks:
        status = "needs_fix"
    else:
        status = "ready"
    
    return status, remarks