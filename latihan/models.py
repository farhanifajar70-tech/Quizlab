from django.db import models


class PaketLatihan(models.Model):
    judul = models.CharField(max_length=150)
    topik = models.CharField(max_length=100)
    aktif = models.BooleanField(default=True)

    class Meta:
        verbose_name = "paket latihan"
        verbose_name_plural = "paket latihan"

    def __str__(self):
        return self.judul


class Soal(models.Model):
    PILIHAN = [(huruf, huruf) for huruf in "ABCD"]

    paket = models.ForeignKey(
        PaketLatihan,
        on_delete=models.CASCADE,
        related_name="soal",
    )
    pertanyaan = models.TextField()
    pilihan_a = models.CharField(max_length=255)
    pilihan_b = models.CharField(max_length=255)
    pilihan_c = models.CharField(max_length=255)
    pilihan_d = models.CharField(max_length=255)
    kunci_jawaban = models.CharField(max_length=1, choices=PILIHAN)
    pembahasan = models.TextField()

    class Meta:
        verbose_name = "soal"
        verbose_name_plural = "soal"

    def __str__(self):
        return self.pertanyaan