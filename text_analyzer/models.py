from django.db import models


class WordAnalysis(models.Model):
    word = models.CharField(max_length=100)
    frequency = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-frequency']