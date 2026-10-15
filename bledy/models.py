from django.db import models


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
