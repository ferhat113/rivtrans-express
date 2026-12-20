from django.shortcuts import render

PRESTATIONS = [
    {"icon": "⚡", "title": "Transport express",
     "text": "Enlèvement et livraison urgents, en direct, pour vos colis et marchandises jusqu'à 3,5 t."},
    {"icon": "🔁", "title": "Tournée régulière",
     "text": "Des tournées programmées (quotidiennes, hebdomadaires…) pour les commerces, artisans et entreprises."},
    {"icon": "📦", "title": "Livraison sur site",
     "text": "Livraison directement chez le client ou sur le chantier, à la date et à l'adresse de votre choix."},
    {"icon": "🏭", "title": "Logistique",
     "text": "Acheminement, distribution et messagerie : nous organisons le transport de vos marchandises de bout en bout."},
    {"icon": "🚐", "title": "Location avec chauffeur",
     "text": "Location de véhicule utilitaire avec ou sans chauffeur, pour vos déménagements ou vos pics d'activité."},
]


def home(request):
    return render(request, "website/home.html", {"prestations": PRESTATIONS})


def about(request):
    return render(request, "website/about.html")


def services(request):
    return render(request, "website/services.html", {"prestations": PRESTATIONS})


def legal(request):
    return render(request, "website/legal.html")
