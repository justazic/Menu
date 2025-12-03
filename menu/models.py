from django.db import models

class TaomKategoriyasi(models.Model):
    nomi = models.CharField(max_length=100, unique=True)
    tavsif = models.TextField(blank=True, null=True)

    class Meta:
        verbose_name = "Taom Kategoriyasi"
        verbose_name_plural = "Taom Kategoriyalari"

    def __str__(self):
        return self.nomi

class Taom(models.Model):
    kategoriya = models.ForeignKey(
        TaomKategoriyasi,
        on_delete=models.CASCADE,
        related_name='taomlar'
    )
    sarlavha = models.CharField(max_length=200)
    matn = models.TextField()
    narxi = models.DecimalField(max_digits=8, decimal_places=2)
    tayyorlanish_vaqti = models.IntegerField(help_text="Daqiqada")
    chop_etilgan_sana = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Taom"
        verbose_name_plural = "Taomlar"
        ordering = ['sarlavha']

    def __str__(self):
        return self.sarlavha