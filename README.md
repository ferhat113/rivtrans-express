# RivTrans express — site vitrine Django

Site vitrine de **RivTrans express** (SARL — transport routier de marchandises, véhicule 4 m³ / 650 kg, Peymeinade — 06, est du Var, France entière).

## Contenu
- Pages publiques : accueil, à propos, services, contact (formulaire de demande / devis), mentions légales.
- Logo cliquable dans la barre du haut : retour à la page d'accueil.
- Barre du haut et pied de page en bleu.
- Formulaire de contact : champs obligatoires marqués d'un `*` (Nom, Prénom, Téléphone, E-mail, Adresse d'enlèvement, Adresse de livraison, Date de livraison), texte d'aide dans chaque champ, choix de la prestation (Transport express, Tournée régulière, Messagerie et distribution, Petit déménagement, Location avec chauffeur, Autres).
- Les demandes sont enregistrées en base (Django Admin → « Demandes de contact ») et notifiées par e-mail à `Rivtransexpress06@gmail.com`.
- La partie « suivi de colis » a été retirée.

## Lancer en local (développement)
1. Installer Docker Desktop (Windows/macOS) ou Docker Engine + Compose (Linux).
2. Copier `.env.example` vers `.env`.
3. Remplacer `DJANGO_SECRET_KEY` et `POSTGRES_PASSWORD` par des valeurs locales robustes.
4. Exécuter :

```bash
docker compose up --build
```

5. Ouvrir http://localhost:8000
6. Créer le compte administrateur dans un second terminal :

```bash
docker compose exec web python manage.py createsuperuser
```

7. Ouvrir http://localhost:8000/admin/

> Si vous aviez déjà lancé l'ancienne version, supprimez l'ancienne base avec `docker compose down -v` avant de relancer (le schéma du formulaire a changé).

## Informations de l'entreprise
Elles sont définies par défaut dans `website/context_processors.py` et modifiables via `.env` (`COMPANY_*`).

## E-mails
Sans `EMAIL_HOST`, les notifications s'affichent dans la console. Pour Gmail, renseigner `EMAIL_HOST=smtp.gmail.com`, `EMAIL_HOST_USER` et un **mot de passe d'application** Google dans `.env`.

## Production avec Caddy (HTTPS automatique)
Architecture : **Caddy (80/443) → Gunicorn (Django) → PostgreSQL**. Seul Caddy est exposé ; Django et PostgreSQL restent internes.

1. Pointez le DNS de votre domaine vers le serveur et ouvrez les ports **80 et 443**.
2. Dans `.env`, définissez (voir `.env.example`) :

```env
DOMAIN=www.mon-domaine.fr
DJANGO_DEBUG=False
DJANGO_SECRET_KEY=<python -c "import secrets; print(secrets.token_urlsafe(64))">
DJANGO_ALLOWED_HOSTS=www.mon-domaine.fr
DJANGO_CSRF_TRUSTED_ORIGINS=https://www.mon-domaine.fr
DJANGO_ADMIN_URL=gestion-xxxxxxxx/
POSTGRES_PASSWORD=<mot de passe robuste>
```

3. Lancez :

```bash
docker compose -f docker-compose.prod.yml up -d --build
docker compose -f docker-compose.prod.yml exec web python manage.py createsuperuser
```

Caddy obtient et renouvelle seul le certificat Let's Encrypt, redirige HTTP vers HTTPS et transmet le client réel à Django.
Test local : `DOMAIN=localhost` (certificat interne de Caddy, avertissement du navigateur attendu).
Le fichier `caddy/Caddyfile` contient aussi un exemple (commenté) pour restreindre l'administration à vos adresses IP.

## Sécurité intégrée
- **Clé secrète** : si `DJANGO_DEBUG=False`, le site refuse de démarrer sans `DJANGO_SECRET_KEY` robuste (40 caractères minimum, pas la valeur d'exemple).
- **Limitation du formulaire de contact** : par défaut 5 demandes enregistrées par IP et par heure (`CONTACT_RATE_LIMIT`, `CONTACT_RATE_WINDOW`), avec un plafond plus large sur les tentatives invalides. S'ajoute au champ piège anti-robots.
- **Bootstrap hébergé localement** (`static/vendor/bootstrap`) : plus aucun CDN externe, donc aucune ressource tierce à contrôler.
- **En-têtes** : HSTS (1 an), Content-Security-Policy stricte (aucune source externe), Permissions-Policy, X-Frame-Options, nosniff, Referrer-Policy, cookies sécurisés.
- **Adresse de l'administration** configurable (`DJANGO_ADMIN_URL`) ; `/admin/` n'existe plus si vous la changez.
- Tests automatiques : `docker compose exec web python manage.py test`.

## Reste à votre charge
- Mot de passe fort pour le compte administrateur (et idéalement restriction par IP dans Caddy, ou django-axes pour limiter les essais de connexion).
- RGPD : durée de conservation des demandes (par ex. 12 mois puis suppression), accès à l'admin limité.
- Sauvegardes régulières de la base PostgreSQL (avec test de restauration), mises à jour des dépendances (`pip-audit`), et `chmod 600 .env`.
- Ne jamais publier `.env` sur GitHub ; révoquer tout mot de passe d'application qui aurait été partagé.
- Les fichiers statiques sont servis par WhiteNoise (`collectstatic` exécuté dans le Dockerfile).
