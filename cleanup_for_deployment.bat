@echo off
echo ========================================
echo Movie Recommendation System Cleanup
echo ========================================
echo.
echo This will remove unnecessary files for deployment
echo Current folder size: ~2GB
echo After cleanup: ~10-20MB
echo.
pause

echo.
echo Removing virtual environment (venv)...
if exist venv rmdir /s /q venv

echo Removing duplicate project folder...
if exist django_auth_full_project rmdir /s /q django_auth_full_project

echo Removing dataset zip files...
if exist ml-latest-small.zip del /q ml-latest-small.zip
if exist movielens_full_dataset.zip del /q movielens_full_dataset.zip

echo Removing dataset folder...
if exist ml-latest-small rmdir /s /q ml-latest-small

echo Removing large CSV files (will use TMDB API instead)...
if exist ratings.csv del /q ratings.csv
if exist movies.csv del /q movies.csv

echo Removing test files...
if exist test_hybrid_poster.py del /q test_hybrid_poster.py
if exist test_hybrid.py del /q test_hybrid.py
if exist test_poster.py del /q test_poster.py
if exist test_tmdb.py del /q test_tmdb.py

echo Removing Python cache files...
for /d /r . %%d in (__pycache__) do @if exist "%%d" rmdir /s /q "%%d"
for /r . %%f in (*.pyc) do @if exist "%%f" del /q "%%f"
for /r . %%f in (*.pyo) do @if exist "%%f" del /q "%%f"

echo.
echo ========================================
echo Cleanup Complete!
echo ========================================
echo.
echo Next steps for deployment:
echo 1. Install dependencies: pip install -r requirements.txt
echo 2. Set up .env file with your TMDB_API_KEY
echo 3. Run migrations: python manage.py migrate
echo 4. Deploy to your hosting platform
echo.
pause
