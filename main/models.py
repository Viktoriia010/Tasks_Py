import uuid

from django.db import models

# Create your models here.


class Author(models.Model):
    id = models.UUIDField(primary_key=True,
                          default=uuid.uuid4)
    name = models.CharField(max_length=255)

    class Meta:
        db_table="drf_authors"

class Theme(models.Model):
    id = models.UUIDField(primary_key=True,
                          default=uuid.uuid4)
    name = models.CharField(max_length=255)

    class Meta:
        db_table="drf_themes"

class Poem(models.Model):
    id = models.UUIDField(primary_key=True,
                          default=uuid.uuid4)
    name = models.CharField(max_length=255)
    text = models.TextField()
    authors = models.ManyToManyField(Author)
    themes = models.ManyToManyField(Theme)

    class Meta:
        db_table="drf_poems"
