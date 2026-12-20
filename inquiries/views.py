import logging

from django.conf import settings
from django.contrib import messages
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


def contact(request):
    form = ContactMessageForm(request.POST if request.method == "POST" else None)
    if request.method == "POST" and form.is_valid():
        _notify(form.save())
        messages.success(request, "Votre demande a bien été envoyée. Nous vous recontactons très rapidement.")
        return redirect("inquiries:contact")
    return render(request, "inquiries/contact.html", {"form": form})
