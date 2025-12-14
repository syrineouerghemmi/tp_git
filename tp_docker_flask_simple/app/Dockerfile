# Étape 1 : image de base
FROM python:3.10-slim

# Étape 2 : dossier de travail
WORKDIR /app

# Étape 3 : copie des fichiers nécessaires
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Étape 4 : copie du code source
COPY app.py .

# Étape 5 : port exposé
EXPOSE 5000

# Étape 6 : commande de démarrage
CMD ["python", "app.py"]