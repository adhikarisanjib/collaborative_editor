from django.db import models

from django.conf import settings


class Document(models.Model):
    title = models.CharField(max_length=255)
    content = models.TextField()
    users = models.ManyToManyField(settings.AUTH_USER_MODEL, related_name='documents')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
    