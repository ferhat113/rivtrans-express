from django.urls import path
from django.views.generic import RedirectView

from . import views

app_name = "inquiries"
urlpatterns = [
    path("contact/", views.contact, name="contact"),
    # Ancienne page de devis : le formulaire de contact la remplace.
    path("devis/", RedirectView.as_view(pattern_name="inquiries:contact", permanent=True), name="quote"),
]
