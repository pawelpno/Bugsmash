# import elementów bez konieczności wpisywania pełnej nazwy pakietu
from django.contrib import admin
from bledy.models import Gra, Zgloszenie, Komentarz


# rejestracja modeli w panelu administratora
admin.site.register(Gra)
admin.site.register(Zgloszenie)
admin.site.register(Komentarz)
