from django.db import models
from django.utils import timezone


class Gra(models.Model):
    """Gra komputerowa, której dotyczą zgłoszenia błędów."""

    PLATFORMA = (
        ("PC", "PC"),
        ("PS", "PlayStation"),
        ("XB", "Xbox"),
        ("NS", "Nintendo Switch"),
    )

    tytul = models.CharField(max_length=200, unique=True, verbose_name="tytuł gry")
    producent = models.CharField(max_length=100)
    platforma = models.CharField(max_length=2, choices=PLATFORMA, default="PC")
    data_wydania = models.DateField()

    def __str__(self):
        return self.tytul

    def get_absolute_url(self):
        return "/gry/%d/" % self.id


class Zgloszenie(models.Model):
    """Pojedyncze zgłoszenie błędu w grze."""

    PRIORYTET = (
        ("N", "niski"),
        ("S", "średni"),
        ("W", "wysoki"),
        ("K", "krytyczny"),
    )

    STATUS = (
        ("N", "nowe"),
        ("W", "w trakcie"),
        ("R", "rozwiązane"),
        ("O", "odrzucone"),
    )

    gra = models.ForeignKey(Gra, on_delete=models.CASCADE)
    tytul = models.CharField(max_length=200)
    opis = models.TextField()
    zglaszajacy = models.CharField(max_length=30, verbose_name="zgłaszający")
    wersja_gry = models.CharField(max_length=20, blank=True)
    priorytet = models.CharField(max_length=1, choices=PRIORYTET, default="S")
    status = models.CharField(max_length=1, choices=STATUS, default="N")
    data_zgloszenia = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return self.tytul

    def get_absolute_url(self):
        return "/zgloszenia/%d/" % self.id


class Komentarz(models.Model):
    """Komentarz dodany do zgłoszenia błędu."""

    zgloszenie = models.ForeignKey(Zgloszenie, on_delete=models.CASCADE)
    nick = models.CharField(max_length=30)
    tekst = models.TextField()
    data = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return self.nick
