import logging

from django.conf import settings
from django.contrib import messages
from django.core.cache import cache
from django.core.mail import send_mail
from django.shortcuts import redirect, render

from .forms import ContactMessageForm

logger = logging.getLogger(__name__)


def _notify(contact):
    body = (
        f"Nouvelle demande de {contact.first_name} {contact.last_name}\n\n"
        f"Téléphone : {contact.phone}\nE-mail : {contact.email}\n"
        f"Prestation : {contact.get_prestation_display() or '—'}\n"
        f"Enlèvement : {contact.pickup_address}\nLivraison : {contact.delivery_address}\n"
        f"Date de livraison : {contact.delivery_date:%d/%m/%Y}\n\n{contact.message}"
    )
    try:
        send_mail(f"[Site] Nouvelle demande — {contact.last_name} {contact.first_name}", body,
                  settings.DEFAULT_FROM_EMAIL, [settings.CONTACT_NOTIFICATION_EMAIL],
                  fail_silently=False)
    except Exception:  # la demande reste enregistrée en base même si l'e-mail échoue
        logger.exception("Échec de l'envoi de la notification de contact")


def _client_ip(request):
    """Adresse IP du visiteur. Derrière Caddy, on lit l'en-tête X-Forwarded-For
    (Caddy le réécrit : le client ne peut pas le falsifier)."""
    if settings.BEHIND_PROXY:
        forwarded = request.META.get("HTTP_X_FORWARDED_FOR", "")
        if forwarded:
            return forwarded.split(",")[-1].strip()
    return request.META.get("REMOTE_ADDR", "unknown")


def _hit(key):
    """Incrémente un compteur avec expiration et renvoie sa nouvelle valeur."""
    window = settings.CONTACT_RATE_WINDOW
    cache.add(key, 0, window)
    try:
        return cache.incr(key)
    except ValueError:
        cache.set(key, 1, window)
        return 1


def _too_many(request):
    messages.error(request, "Trop de demandes envoyées depuis votre connexion. "
                            "Réessayez plus tard ou appelez-nous directement.")
    return render(request, "inquiries/contact.html", {"form": ContactMessageForm()}, status=429)


def contact(request):
    if request.method != "POST":
        return render(request, "inquiries/contact.html", {"form": ContactMessageForm()})

    ip = _client_ip(request)
    limit = settings.CONTACT_RATE_LIMIT
    # Plafond large sur toutes les tentatives (y compris invalides) pour bloquer le martelage.
    if _hit(f"contact-attempts:{ip}") > limit * 6:
        return _too_many(request)

    form = ContactMessageForm(request.POST)
    if form.is_valid():
        # Plafond strict sur les demandes réellement enregistrées.
        if cache.get(f"contact-sent:{ip}", 0) >= limit:
            return _too_many(request)
        _notify(form.save())
        _hit(f"contact-sent:{ip}")
        messages.success(request, "Votre demande a bien été envoyée. Nous vous recontactons très rapidement.")
        return redirect("inquiries:contact")
    return render(request, "inquiries/contact.html", {"form": form})
