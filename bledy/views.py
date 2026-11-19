from django.shortcuts import render
from django.views.generic import TemplateView, ListView, DetailView

from bledy.models import Gra, Zgloszenie


# ---------------------------------------------------------------------------
# Widoki funkcyjne
# ---------------------------------------------------------------------------


def index(request):
    """Strona główna systemu - krótkie podsumowanie bazy zgłoszeń."""
    gry = Gra.objects.all()
    zgloszenia = Zgloszenie.objects.all()
    # filter() i exclude() można łączyć potokowo
    krytyczne = Zgloszenie.objects.filter(priorytet="K").exclude(status="R")
    return render(
        request,
        "bledy/index.html",
        {"gry": gry, "zgloszenia": zgloszenia, "krytyczne": krytyczne},
    )


# ---------------------------------------------------------------------------
# Widoki generyczne
# ---------------------------------------------------------------------------


class PomocView(TemplateView):
    """Statyczna strona z instrukcją obsługi systemu."""

    template_name = "bledy/pomoc.html"


class GraListView(ListView):
    """Lista gier - szablon bledy/gra_list.html (nazwa modelu + _list.html)."""

    model = Gra


class GraDetailView(DetailView):
    """Szczegóły gry - szablon bledy/gra_detail.html."""

    model = Gra


class ZgloszenieListView(ListView):
    """Lista zgłoszeń - szablon bledy/zgloszenie_list.html."""

    model = Zgloszenie


class ZgloszenieDetailView(DetailView):
    """Szczegóły zgłoszenia - szablon bledy/zgloszenie_detail.html."""

    model = Zgloszenie
