from django.db import models

# Create your models here.
class Event(models.Model):
    title = models.CharField(max_length=50)
    description = models.TextField()
    event_date = models.DateField()
    location = models.CharField(max_length=200)
    poster = models.ImageField(upload_to="event_posters/")
    created_at = models.DateTimeField(auto_now_add=True)
