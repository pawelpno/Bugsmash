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
    path("gry/nowa/", views.nowa_gra, name="nowa_gra"),
    path("gry/<int:pk>/", views.GraDetailView.as_view(), name="gra"),
    path("gry/<int:pk>/zgloszenia/", views.zgloszenia_gry, name="zgloszenia_gry"),
    # zgłoszenia błędów
    path("zgloszenia/", views.ZgloszenieListView.as_view(), name="zgloszenia"),
    path("zgloszenia/nowe/", views.nowe_zgloszenie, name="nowe_zgloszenie"),
    path("zgloszenia/<int:pk>/", views.ZgloszenieDetailView.as_view(), name="zgloszenie"),
    # komentarze - osobna podstrona dla każdego zgłoszenia
    path("zgloszenia/<int:pk>/komentarze/", views.komentarze, name="komentarze"),
]
