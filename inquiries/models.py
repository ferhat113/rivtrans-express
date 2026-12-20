from django.db import models


class ContactMessage(models.Model):
    class Prestation(models.TextChoices):
        EXPRESS = "express", "Transport express"
        TOURNEE = "tournee", "Tournée régulière"
        MESSAGERIE = "messagerie", "Messagerie et distribution"
        DEMENAGEMENT = "demenagement", "Petit déménagement"
        LOCATION_AVEC = "location_avec", "Location avec chauffeur"
        LOCATION_SANS = "location_sans", "Location sans chauffeur"
        AUTRES = "autres", "Autres"

    last_name = models.CharField("Nom", max_length=80)
    first_name = models.CharField("Prénom", max_length=80)
    phone = models.CharField("Téléphone", max_length=30)
    email = models.EmailField("E-mail")
    pickup_address = models.CharField("Adresse d'enlèvement", max_length=255)
    delivery_address = models.CharField("Adresse de livraison", max_length=255)
    delivery_date = models.DateField("Date de livraison")
    prestation = models.CharField("Prestation", max_length=20, choices=Prestation.choices, blank=True)
    message = models.TextField("Message", blank=True)
    created_at = models.DateTimeField("Reçu le", auto_now_add=True)
    handled = models.BooleanField("Traité", default=False)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "demande de contact"
        verbose_name_plural = "demandes de contact"

    def __str__(self):
        return f"{self.last_name} {self.first_name} — {self.delivery_date:%d/%m/%Y}"
