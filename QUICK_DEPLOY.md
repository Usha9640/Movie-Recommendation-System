# 🚀 Quick Deployment Reference

## Step 1: Clean Up (Run Once)
```bash
cleanup_for_deployment.bat
```
**Result:** 2 GB → 10 MB ✅

## Step 2: Deploy

### Option A: Heroku
```bash
heroku create
heroku config:set TMDB_API_KEY=your_key
git push heroku main
```

### Option B: Railway/Render
1. Connect GitHub repo
2. Add env var: `TMDB_API_KEY`
3. Click Deploy

### Option C: PythonAnywhere
```bash
# Upload files, then:
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
# Configure WSGI
```

### Option D: VPS (DigitalOcean, AWS, etc.)
```bash
git clone your-repo
cd Movie_Recommendation_System
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install -r requirements.txt
python manage.py migrate
python manage.py collectstatic
gunicorn Movie_Recommendation_System.wsgi
```

## Environment Variables Needed
```
TMDB_API_KEY=your_tmdb_api_key
SECRET_KEY=your_django_secret_key
DEBUG=False
ALLOWED_HOSTS=your-domain.com,www.your-domain.com
```

## Test Locally First
```bash
python manage.py runserver
# Visit: http://localhost:8000/emotion/recommend_by_emotion/neutral/
```

## Troubleshooting

**"No module named 'dotenv'"**
```bash
pip install python-dotenv
```

**"TMDB API not working"**
- Check .env file exists
- Verify TMDB_API_KEY is correct
- Get key from: https://www.themoviedb.org/settings/api

**"Static files not loading"**
```bash
python manage.py collectstatic
```

## File Sizes After Cleanup
- ✅ Core app: ~10 MB
- ❌ venv: 0 MB (create on server)
- ❌ Datasets: 0 MB (using API)
- ❌ Duplicates: 0 MB (removed)

## What Got Removed?
- venv/ (355 MB)
- django_auth_full_project/ (362 MB)
- Dataset files (6 MB)
- Test files
- Cache files

## Need More Help?
- 📖 Read: DEPLOYMENT_GUIDE.md
- 📋 Check: CLEANUP_SUMMARY.md
- ⚙️ Setup: SETUP_INSTRUCTIONS.md
