# Cashio Backend API

Kichik biznes kirim/chiqim boshqaruv tizimi backend API.

## Texnologiyalar

- Django 6.1.4
- Django REST Framework
- PostgreSQL / SQLite
- Google Gemini AI
- Jazzmin Admin

## Features

- Gmail orqali email autentifikatsiya
- JWT token authentication
- Kategoriyalar boshqaruvi
- Kirim/chiqim tranzaksiyalari
- AI: ovozdan matn va kategoriya tavsiyasi (Gemini)
- Admin panel (Jazzmin)
- Swagger API documentation

## Local ishga tushirish

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # Linux/Mac

pip install -r requirements.txt

# .env yarating
cp .env.example .env

python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## API Endpoints

| Method | URL | Tavsif |
|--------|-----|--------|
| POST | /api/auth/register/ | Ro'yxatdan o'tish |
| POST | /api/auth/verify-email/ | Email tasdiqlash |
| POST | /api/auth/login/ | Login |
| POST | /api/auth/logout/ | Logout |
| GET | /api/auth/profile/ | Profil |
| GET/POST | /api/categories/ | Kategoriyalar |
| GET/PUT/DELETE | /api/categories/{id}/ | Kategoriya detail |
| GET/POST | /api/transactions/ | Tranzaksiyalar |
| GET/PUT/DELETE | /api/transactions/{id}/ | Tranzaksiya detail |
| GET | /api/transactions/summary/ | Oylik hisobot |
| POST | /api/ai/speech-to-category/ | AI - ovoz → kategoriya |

## Admin Panel

URL: `/admin/`

## API Docs

- Swagger UI: `/api/docs/`
- ReDoc: `/api/redoc/`
- Schema: `/api/schema/`

## Environment Variables

```env
DEBUG=True
SECRET_KEY=your-secret-key
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
GEMINI_API_KEY=your-gemini-api-key
```

## Deployment

PythonAnywhere deployment: `DEPLOYMENT.md` ga qarang
