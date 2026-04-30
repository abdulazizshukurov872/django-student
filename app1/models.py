from django.db import models
from django.utils.text import slugify

class Student(models.Model):
    name = models.CharField(max_length=100)
    surename = models.CharField(max_length=100)
    age = models.IntegerField(default=18)
    email = models.EmailField(unique=True)
    bio = models.TextField(blank=True, null=True)
    picture = models.ImageField(upload_to='profile_pic/', blank=True, null=True)
    slug = models.SlugField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(f"{self.name}-{self.surename}")
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name