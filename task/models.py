from django.db import models
from django.utils.text import slugify
from django.contrib.auth.models import User



class Task(models.Model):
    owner = models.ForeignKey(User, on_delete=models.CASCADE)
    slug = models.SlugField(blank=True, null=True)
    title = models.CharField(max_length=250)
    description = models.TextField(blank=True, null=True)
    is_completed = models.BooleanField(default=False)
    Created = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = "Task"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)


    def __str__(self):
        return self.title

