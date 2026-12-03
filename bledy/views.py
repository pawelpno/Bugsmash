from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import TemplateView, ListView, DetailView
from django.utils import timezone

from bledy.models import Gra, Zgloszenie, Komentarz
from bledy.forms import GraForm, ZgloszenieForm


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


def zgloszenia_gry(request, pk):
    """Lista zgłoszeń dotyczących wybranej gry."""
    gra = get_object_or_404(Gra, pk=pk)
    zgloszenia = Zgloszenie.objects.filter(gra=gra)
    return render(
        request,
        "bledy/zgloszenia_gry.html",
        {"gra": gra, "zgloszenia": zgloszenia},
    )


def komentarze(request, pk):
    """Osobna podstrona z komentarzami do wybranego zgłoszenia."""
    zgloszenie = get_object_or_404(Zgloszenie, pk=pk)
    lista_komentarzy = Komentarz.objects.filter(zgloszenie=zgloszenie)
    return render(
        request,
        "bledy/komentarze.html",
        {"zgloszenie": zgloszenie, "komentarze": lista_komentarzy},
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


# ---------------------------------------------------------------------------
# Formularze
# ---------------------------------------------------------------------------


def nowa_gra(request):
    """Dodawanie gry z wykorzystaniem formularza zbudowanego z modelu."""
    if request.method == "POST":
        form = GraForm(request.POST)
        if form.is_valid():
            gra = form.save()
            # przekazanie obiektu - adres pobierany z get_absolute_url()
            return redirect(gra)
    else:
        form = GraForm()
    return render(request, "bledy/gra_form.html", {"form": form})


def nowe_zgloszenie(request):
    """Zgłoszenie nowego błędu w grze."""
    if request.method == "POST":
        # tworzenie instancji formularza i wypełnienie jej danymi z żądania
        form = ZgloszenieForm(request.POST)
        if form.is_valid():
            # po poprawnej walidacji dane są dostępne w słowniku cleaned_data
            zgloszenie = Zgloszenie(
                gra=form.cleaned_data["gra"],
                tytul=form.cleaned_data["tytul"],
                opis=form.cleaned_data["opis"],
                zglaszajacy=form.cleaned_data["zglaszajacy"],
                priorytet=form.cleaned_data["priorytet"],
                data_zgloszenia=timezone.now(),
            )
            zgloszenie.save()
            return redirect(zgloszenie)
    else:
        # jeżeli nie nastąpiło żądanie POST, tworzona jest pusta forma
        form = ZgloszenieForm()
    return render(request, "bledy/zgloszenie_form.html", {"form": form})
