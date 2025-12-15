# --- Étape 1 : Builder 
FROM python:3.9-slim as builder

WORKDIR /app

# On copie les requirements pour les installer
COPY requirements.txt .

# On installe les dépendances dans un dossier
RUN pip install --no-cache-dir --target=/app/dependencies -r requirements.txt

# --- Étape 2 : Finale 
FROM python:3.9-slim

WORKDIR /app

# On copie UNIQUEMENT les dépendances préparées à l'étape 1
# --from=builder est la commande magique du multi-stage
COPY --from=builder /app/dependencies /usr/local/lib/python3.9/site-packages/

# On copie le code de l'application
COPY . .

# Sécurité : Utilisateur non-root
RUN useradd -m monuser
USER monuser

EXPOSE 5000

# On s'assure que Python trouve bien les paquets
ENV PYTHONPATH=/usr/local/lib/python3.9/site-packages/

CMD ["python", "app.py"]