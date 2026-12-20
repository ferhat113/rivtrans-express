# RivTrans express — site vitrine Django

Site vitrine de **RivTrans express** (SARL — transport routier de marchandises, véhicule 4 m³ / 650 kg, Peymeinade — 06, est du Var, France entière).

## Contenu
- Pages publiques : accueil, à propos, services, contact (formulaire de demande / devis), mentions légales.
- Logo cliquable dans la barre du haut : retour à la page d'accueil.
- Barre du haut et pied de page en bleu.
- Formulaire de contact : champs obligatoires marqués d'un `*` (Nom, Prénom, Téléphone, E-mail, Adresse d'enlèvement, Adresse de livraison, Date de livraison), texte d'aide dans chaque champ, choix de la prestation (Transport express, Tournée régulière, Messagerie et distribution, Petit déménagement, Location avec chauffeur, Location sans chauffeur, Autres).
- Les demandes sont enregistrées en base (Django Admin → « Demandes de contact ») et notifiées par e-mail à `Rivtransexpress06@gmail.com`.
- La partie « suivi de colis » a été retirée.

## Lancer en local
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

## Important
- Socle de développement : le `runserver` du `docker-compose.yml` est réservé au local. En production : Gunicorn derrière Nginx, HTTPS, `DJANGO_DEBUG=False`, `DJANGO_ALLOWED_HOSTS` et `DJANGO_CSRF_TRUSTED_ORIGINS` stricts, secrets hors du dépôt, sauvegardes.
- Les fichiers statiques sont servis par WhiteNoise (`collectstatic` exécuté dans le Dockerfile).
- Ne jamais publier `.env` sur GitHub.
- Protection anti-spam : champ piège invisible ; pas de CAPTCHA ni de limitation de débit.
