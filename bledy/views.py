from django.shortcuts import render
from django.views.generic import TemplateView, ListView, DetailView

from bledy.models import Gra, Zgloszenie


# ---------------------------------------------------------------------------
# Widoki funkcyjne
# ---------------------------------------------------------------------------


def index(request):
    """Strona główna systemu."""
    return render(request, "bledy/index.html")


# ---------------------------------------------------------------------------
# Widoki generyczne
# ---------------------------------------------------------------------------


class PomocView(TemplateView):
    """Statyczna strona z instrukcją obsługi systemu."""

    template_name = "bledy/pomoc.html"


class GraListView(ListView):
    """Lista gier - szablon bledy/gra_list.html (nazwa modelu + _list.html)."""

    model = Gra


class ZgloszenieListView(ListView):
    """Lista zgłoszeń - szablon bledy/zgloszenie_list.html."""

    model = Zgloszenie


class ZgloszenieDetailView(DetailView):
    """Szczegóły zgłoszenia - szablon bledy/zgloszenie_detail.html."""

    model = Zgloszenie
