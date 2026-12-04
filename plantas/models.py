from django.db import models


class Planta(models.Model):
    CATEGORIAS = [
        ('flor', '🌸 Flor'),
        ('hortalica', '🥬 Hortaliça'),
        ('erva', '🌿 Erva aromática'),
        ('suculenta', '🌵 Suculenta'),
        ('fruta', '🍓 Frutífera'),
    ]

    nome = models.CharField(max_length=50)
    categoria = models.CharField(max_length=20, choices=CATEGORIAS)
    rega_dias = models.PositiveIntegerField(default=3)
    descricao = models.TextField(blank=True)
    regas = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['nome']

    def __str__(self):
        return self.nome
