from django.db import models

class PangkatGolongan(models.Model):
    nama = models.CharField(max_length=100)
    keterangan = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.nama

