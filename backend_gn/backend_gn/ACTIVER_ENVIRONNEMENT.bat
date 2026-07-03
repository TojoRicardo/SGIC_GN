@echo off
echo ========================================
echo   ACTIVATION ENVIRONNEMENT PYTHON
echo   Gendarmerie Nationale - SGIC
echo ========================================
echo.
echo Activation de arcface_env...
call arcface_env\Scripts\activate.bat
echo.
echo ✅ Environnement actif: arcface_env
echo.
echo Packages disponibles:
echo   - Django 4.2.7
echo   - Django REST Framework 3.14.0
echo   - InsightFace 0.7.3 (ArcFace)
echo   - ONNX Runtime 1.23.2
echo   - Toutes les dépendances du projet
echo.
echo ========================================
echo   COMMANDES DISPONIBLES:
echo ========================================
echo   python manage.py runserver    → Lancer le serveur
echo   python manage.py migrate      → Appliquer les migrations
echo   python manage.py generer_embeddings → Générer les embeddings
echo   python intelligence_artificielle/test_arcface_api.py → Tester l'API
echo ========================================
echo.

