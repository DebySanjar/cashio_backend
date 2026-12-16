    import json
import google.generativeai as genai
from django.conf import settings
from categories.models import Category


def _model():
    genai.configure(api_key=settings.GEMINI_API_KEY)
    return genai.GenerativeModel('gemini-1.5-flash')


def transcribe_audio(audio_bytes: bytes, mime_type: str = 'audio/webm') -> str:
    model = _model()
    response = model.generate_content([
        {'mime_type': mime_type, 'data': audio_bytes},
        'Bu audio yozuvni to\'liq matn shaklida qaytargin. Faqat matnni qaytargin.'
    ])
    return response.text.strip()


def suggest_category(text: str, user) -> dict:
    categories = Category.objects.filter(user=user)

    if not categories.exists():
        return {'transcription': text, 'category_id': None, 'category_name': None, 'type': None, 'confidence': 'low'}

    category_list = '\n'.join([
        f'- id: {cat.id}, name: {cat.name}, type: {cat.type}'
        for cat in categories
    ])

    prompt = f"""
Quyidagi matn asosida eng mos kategoriyani tanlang va JSON formatida qaytaring.
Matn: "{text}"
Mavjud kategoriyalar:
{category_list}
Javob faqat JSON bolsin:
{{"category_id": "uuid yoki null", "category_name": "nom yoki null", "type": "income yoki expense yoki null", "confidence": "high yoki medium yoki low"}}
"""
    model = _model()
    response = model.generate_content(prompt)
    raw = response.text.strip()

    if raw.startswith('```'):
        raw = raw.split('```')[1]
        if raw.startswith('json'):
            raw = raw[4:]

    try:
        result = json.loads(raw.strip())
    except json.JSONDecodeError:
        result = {'category_id': None, 'category_name': None, 'type': None, 'confidence': 'low'}

    result['transcription'] = text
    return result
