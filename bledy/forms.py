from django import forms
from bledy.models import Gra, Zgloszenie


class GraForm(forms.ModelForm):
    """Formularz dodawania gry zbudowany na podstawie modelu (ModelForm)."""

    class Meta:
        model = Gra
        fields = ["tytul", "producent", "platforma", "data_wydania"]
        labels = {
            "tytul": "Tytuł gry",
            "producent": "Producent",
            "platforma": "Platforma",
            "data_wydania": "Data wydania (RRRR-MM-DD)",
        }


class ZgloszenieForm(forms.Form):
    """Formularz zgłoszenia błędu zbudowany na klasie Form."""

    gra = forms.ModelChoiceField(queryset=Gra.objects.all(), label="Gra")
    tytul = forms.CharField(label="Tytuł zgłoszenia", max_length=200)
    opis = forms.CharField(label="Opis błędu", widget=forms.Textarea)
    zglaszajacy = forms.CharField(label="Zgłaszający", max_length=30)
    priorytet = forms.ChoiceField(label="Priorytet", choices=Zgloszenie.PRIORYTET)
