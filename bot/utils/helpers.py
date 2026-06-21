import re

def split_svodka(text: str) -> list:
   
   
    blocks = re.split(r'\n(?=Новость \d+)', text.strip())
    if len(blocks) == 1:
       
        return [text]
    return [b.strip() for b in blocks if b.strip()]

def parse_news_block(block: str) -> dict:
   
    fields = {}
    lines = block.split('\n')
    current_field = None
    for line in lines:
        if ':' in line:
            key, _, value = line.partition(':')
            key = key.strip().lower()
            value = value.strip()
            if key in ['название', 'заголовок']:
                fields['title'] = value
            elif key == 'дата':
                fields['date'] = value
            elif key == 'время':
                fields['time'] = value
            elif key == 'место':
                fields['place'] = value
            elif key == 'описание':
                fields['description'] = value
            elif key == 'ссылка':
                fields['source_link'] = value
    return fields

def clean_text(text: str) -> str:
    """Убирает лишние пробелы и пустые строки."""
    return '\n'.join(line.strip() for line in text.split('\n') if line.strip())