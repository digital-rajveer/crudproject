from django.db import models

class Entry(models.Model):
    name = models.CharField(max_length=120)
    email = models.EmailField()
    contact_number = models.CharField(max_length=24, blank=True, default='')
    address = models.TextField(blank=True, default='')
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.email}"
