# Étape 1 : utiliser une image de base officielle
FROM nginx:latest

# Étape 2 : copier notre page HTML dans le dossier web du serveur
COPY index.html /usr/share/nginx/html/index.html

# Étape 3 : exposer le port 80
EXPOSE 80

# Étape 4 : indiquer la commande par défaut
CMD ["nginx", "-g", "daemon off;"] 
