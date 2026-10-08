# Deklaracja adresów URL dla całego projektu - rodzaj spisu treści.
from django.contrib import admin
from django.urls import path


urlpatterns = [
    path("admin/", admin.site.urls),
]
