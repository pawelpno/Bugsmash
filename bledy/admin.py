# import elementów bez konieczności wpisywania pełnej nazwy pakietu
from django.contrib import admin
from bledy.models import Gra


# rejestracja modeli w panelu administratora
admin.site.register(Gra)
