@echo off
echo ========================================
echo Safe Cleanup - Movie Recommendation System
echo ========================================
echo.
echo This will ONLY remove unnecessary files for deployment:
echo - django_auth_full_project/ folder (362 MB)
echo - Dataset zip files (2 MB)
echo - ml-latest-small/ folder (3 MB)
echo - Test files
echo - Python cache files
echo.
echo Your venv and CSV files will be KEPT so project works same!
echo.
pause

echo.
echo Removing duplicate project folder...
if exist django_auth_full_project rmdir /s /q django_auth_full_project

echo Removing dataset zip files...
if exist ml-latest-small.zip del /q ml-latest-small.zip
if exist movielens_full_dataset.zip del /q movielens_full_dataset.zip

echo Removing dataset folder...
if exist ml-latest-small rmdir /s /q ml-latest-small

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
echo Removed ~367 MB of unnecessary files
echo Your project will work exactly the same!
echo.
echo venv/ - KEPT (your packages are safe)
echo movies.csv - KEPT (needed for recommendations)
echo ratings.csv - KEPT (needed for recommendations)
echo All app folders - KEPT
echo.
pause
