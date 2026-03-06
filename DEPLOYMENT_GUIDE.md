# Deployment Guide - Movie Recommendation System

## Problem Identified
Your project folder is ~2GB due to unnecessary files:
- **venv/** (~355 MB) - Virtual environment
- **django_auth_full_project/** (~362 MB) - Duplicate project
- **Dataset files** (~6 MB) - CSV and ZIP files
- **Test files** - Not needed in production

## Quick Cleanup (Recommended)

### Option 1: Run Cleanup Script
```bash
cleanup_for_deployment.bat
```
This will automatically remove all unnecessary files.

### Option 2: Manual Cleanup
Delete these folders/files:
```
venv/
django_auth_full_project/
ml-latest-small/
ml-latest-small.zip
movielens_full_dataset.zip
movies.csv
ratings.csv
test_*.py files
```

## After Cleanup

Your project will be **~10-20 MB** instead of 2GB!

## Deployment Steps

### 1. On Your Deployment Server

```bash
# Clone or upload your cleaned project
git clone <your-repo>

# Create new virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Set up environment variables
# Create .env file with:
TMDB_API_KEY=your_api_key_here
SECRET_KEY=your_django_secret_key
DEBUG=False
ALLOWED_HOSTS=your-domain.com

# Run migrations
python manage.py migrate

# Collect static files
python manage.py collectstatic

# Run server
python manage.py runserver
```

### 2. For Production Deployment

#### Heroku
```bash
# Install Heroku CLI, then:
heroku create your-app-name
heroku config:set TMDB_API_KEY=your_key
git push heroku main
```

#### Railway/Render
1. Connect your GitHub repository
2. Set environment variables in dashboard
3. Deploy automatically

#### PythonAnywhere
1. Upload cleaned project
2. Create virtual environment
3. Configure WSGI file
4. Set environment variables

## Important Files to Keep

✅ Keep these:
- manage.py
- requirements.txt
- All app folders (emotion_recognition, recommender, accounts)
- Movie_Recommendation_System/ (settings)
- static/ (for static files)
- .env.example (template)
- SETUP_INSTRUCTIONS.md
- .gitignore

❌ Remove these:
- venv/
- django_auth_full_project/
- *.csv, *.zip (datasets)
- test_*.py
- __pycache__/
- *.pyc

## Why This Works

Your app uses **TMDB API** for movie data, so you don't need local CSV files. The API provides:
- Real-time movie data
- Poster images
- Movie details
- No storage needed!

## Troubleshooting

**Q: Will my app still work without CSV files?**
A: Yes! Your app uses TMDB API, not local files.

**Q: What about the database?**
A: SQLite db.sqlite3 is small and needed. Keep it or let Django create a new one.

**Q: Can I delete venv safely?**
A: Yes! Always recreate venv on deployment server. Never deploy venv folder.

## File Size Comparison

| Item | Before | After |
|------|--------|-------|
| Total Size | ~2 GB | ~10-20 MB |
| venv | 355 MB | 0 MB (recreate on server) |
| django_auth_full_project | 362 MB | 0 MB (removed) |
| Datasets | 6 MB | 0 MB (use API) |
| Core App | ~10 MB | ~10 MB (kept) |

## Next Steps

1. Run `cleanup_for_deployment.bat`
2. Test your app locally: `python manage.py runserver`
3. Commit to Git (venv won't be included due to .gitignore)
4. Deploy to your chosen platform
5. Set environment variables on the platform
6. Enjoy your deployed app! 🚀
