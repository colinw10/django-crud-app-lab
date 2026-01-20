from django.db import models
from django.urls import reverse


class Movie(models.Model):
    title = models.CharField(max_length=200)
    year = models.IntegerField()
    genre = models.CharField(max_length=100, blank=True)
    watched = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.title} ({self.year})"

    def get_absolute_url(self):
        return reverse("movies_detail", kwargs={"pk": self.id})
