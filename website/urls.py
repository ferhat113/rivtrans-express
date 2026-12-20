from django.urls import path
from . import views

app_name = "website"
urlpatterns = [
    path("", views.home, name="home"),
    path("a-propos/", views.about, name="about"),
    path("services/", views.services, name="services"),
    path("mentions-legales/", views.legal, name="legal"),
]
