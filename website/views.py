from django.shortcuts import render

PRESTATIONS = [
    {"icon": "⚡", "title": "Transport express",
     "text": "Enlèvement et livraison urgents, en direct, pour vos colis et marchandises (jusqu'à 800 kg/4 m³)."},
    {"icon": "🔁", "title": "Tournée régulière",
     "text": "Des tournées programmées (quotidiennes, hebdomadaires...) pour les commerces, artisans et entreprises."},
    {"icon": "📦", "title": "Messagerie et distribution",
     "text": "Enlèvement et livraison de colis et de petites marchandises d'un point A à un point B, chez le client ou sur le chantier, à la date et à l'adresse de votre choix."},
    {"icon": "🏠", "title": "Petit déménagement",
     "text": "Pour vos petits volumes (studio, quelques meubles, cartons...) : transport de vos affaires d'une adresse à une autre."},
    {"icon": "🚐", "title": "Location avec chauffeur",
     "text": "Un véhicule utilitaire avec son chauffeur pour vos déménagements ou vos pics d'activité."},
    {"icon": "🔑", "title": "Location sans chauffeur",
     "text": "Un véhicule utilitaire à louer sans chauffeur, pour vos déménagements ou vos besoins ponctuels."},
]


def home(request):
    return render(request, "website/home.html", {"prestations": PRESTATIONS})


def about(request):
    return render(request, "website/about.html")


def services(request):
    return render(request, "website/services.html", {"prestations": PRESTATIONS})


def legal(request):
    return render(request, "website/legal.html")
