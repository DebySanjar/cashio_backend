# PythonAnywhere Deployment Guide (FREE Account)

## Muhim: FREE account cheklovi

- ✅ SQLite database
- ✅ Static files
- ✅ Admin panel
- ✅ Swagger UI
- ⚠️ Gemini API (outbound internet cheklangan - ishlamasligi mumkin)
- ⚠️ Email (SMTP cheklangan - development mode ishlatamiz)

## 1. GitHub'ga yuklash

```bash
cd backend
git init
git add .
git commit -m "Initial commit - Cashio backend"
git remote add origin YOUR_GITHUB_REPO_URL
git branch -M main
git push -u origin main
```

## 2. PythonAnywhere Console

PythonAnywhere dashboard → **Consoles** → **Bash** oching:

```bash
git clone YOUR_GITHUB_REPO_URL backend
cd backend
```

## 3. Virtual Environment yaratish

```bash
mkvirtualenv --python=/usr/bin/python3.10 cashio-env
pip install -r requirements.txt
```

## 4. .env faylni yaratish

```bash
nano .env
```

Quyidagini yozing:

```
DEBUG=False
SECRET_KEY=django-insecure-sja&tj(moo5(w4b1a1s&cw^)3-r-3e9yj2r)w%kue4v7owi!i4
EMAIL_HOST_USER=ssss20032201@gmail.com
EMAIL_HOST_PASSWORD=coub ckhi ikzc dcam
GEMINI_API_KEY=AIzaSyAQ.Ab8RN6I_3vPmBOabftwq1KkfhB7DEUxDvBvtSl1BSAhwjCDEhQ
```

CTRL+O → ENTER → CTRL+X (saqlash)

## 5. Database Migration

```bash
python manage.py migrate
python manage.py createsuperuser --email admin@cashio.uz --full_name "Admin"
python manage.py collectstatic --noinput
```

## 6. Web App sozlash

**PythonAnywhere Dashboard → Web → Add a new web app**

- **Framework:** Manual configuration
- **Python version:** Python 3.10

**Source code:**
```
/home/cashioapp/backend
```

**Working directory:**
```
/home/cashioapp/backend
```

**WSGI configuration file:**
Path: `/var/www/cashioapp_pythonanywhere_com_wsgi.py`

Faylni oching va **hamma narsani o'chirib**, quyidagini yozing:

```python
import os
import sys

project_home = '/home/cashioapp/backend'
if project_home not in sys.path:
    sys.path.insert(0, project_home)

os.environ['DJANGO_SETTINGS_MODULE'] = 'backend.settings'

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
```

**Virtual environment:**
```
/home/cashioapp/.virtualenvs/cashio-env
```

**Static files mapping:**

| URL | Directory |
|-----|-----------|
| /static/ | /home/cashioapp/backend/staticfiles |
| /media/ | /home/cashioapp/backend/media |

## 7. Reload

**Web tab → Reload** bosing

## 8. Test

- **Swagger UI**: https://cashioapp.pythonanywhere.com/api/docs/
- **Admin**: https://cashioapp.pythonanywhere.com/admin/
- **API**: https://cashioapp.pythonanywhere.com/api/auth/register/

---

## API Endpoints

Swagger UI da barcha endpoint'lar ko'rsatilgan:
- `/api/auth/` - Authentication
- `/api/categories/` - Kategoriyalar
- `/api/transactions/` - Tranzaksiyalar
- `/api/ai/` - AI features

---

## Yangilanishlar

```bash
cd backend
git pull
python manage.py migrate
python manage.py collectstatic --noinput
```

PythonAnywhere Web tab → **Reload**

---

## FREE account muammolari va yechimlar

**Gemini API ishlamasa:**
- FREE account outbound internet cheklangan
- Local testda ishlaydi, production'da yo'q
- Yechim: Paid account yoki boshqa hosting (Render, Railway)

**Email yuborilmasa:**
- SMTP free account'da cheklangan
- Console email backend ishlatiladi (emaillar log'ga yoziladi)
- Yechim: Paid account

**Static files ko'rinmasa:**
```bash
python manage.py collectstatic --noinput
```

Web tab → Static files mapping to'g'ri ekanligini tekshiring

**Server error:**
Error logs: **Web tab → Log files → Error log**
