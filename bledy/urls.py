# Mapowanie adresów na widoki aplikacji bledy.
# Od Django 2.0 adresy zapisuje się funkcją path() - starsza url()
# z wyrażeniami regularnymi nie jest już potrzebna.
from django.urls import path

from bledy import views


urlpatterns = [
    # strona główna i pomoc
    path("", views.index, name="index"),
    path("pomoc/", views.PomocView.as_view(), name="pomoc"),
    # gry
    path("gry/", views.GraListView.as_view(), name="gry"),
    path("gry/<int:pk>/", views.GraDetailView.as_view(), name="gra"),
    # zgłoszenia błędów
    path("zgloszenia/", views.ZgloszenieListView.as_view(), name="zgloszenia"),
    path("zgloszenia/<int:pk>/", views.ZgloszenieDetailView.as_view(), name="zgloszenie"),
]
