
from django.db import models


class Character(models.Model):

    id = models.BigAutoField(primary_key=True)


    external_id = models.PositiveIntegerField(unique=True)

    name = models.CharField(max_length=255)
    status = models.CharField(max_length=50, blank=True)   # Alive, Dead, unknown
    species = models.CharField(max_length=100, blank=True)
    type = models.CharField(max_length=255, blank=True)
    gender = models.CharField(max_length=50, blank=True)
    origin_name = models.CharField(max_length=255, blank=True)
    location_name = models.CharField(max_length=255, blank=True)
    image = models.URLField(max_length=500, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "characters"
        ordering = ["id"]

    def __str__(self):
        return f"{self.name} (#{self.external_id})"
