from django.db import models
from django.contrib.auth.models import AbstractUser
from django.conf import settings
from django.core.exceptions import ValidationError

# Create your models here.
class Interest(models.Model):
    name = models.CharField(max_length=100)


class User(AbstractUser):
    profile_pic = models.ImageField(upload_to='profile_pics/', default='profile_pics/default-profile-pic.jpg')
    interests = models.ManyToManyField(Interest)


class Event(models.Model):
    EVENT_TYPE_CHOICES = [
        ('physical', 'Physical'),
        ('online', 'Online'),
    ]

    ONLINE_PLATFORM_CHOICES = [
        ('youtube', 'YouTube'),
        ('twitch', 'Twitch'),
        ('zoom', 'Zoom'),
        ('google_meet', 'Google Meet'),
        ('microsoft_teams', 'Microsoft Teams'),
        ('webex', 'Webex'),
    ]

    creator = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    date = models.DateTimeField()
    event_type = models.CharField(max_length=8, choices=EVENT_TYPE_CHOICES, default='physical')
    location = models.CharField(max_length=100, blank=True)
    online_platform = models.CharField(max_length=15, choices=ONLINE_PLATFORM_CHOICES, blank=True)
    online_url = models.URLField(blank=True)
    ticket_price = models.FloatField()
    ticket_quantity = models.IntegerField(default=0)
    thumbnail = models.ImageField(upload_to='event_thumbnails/', default='event_thumbnails/default-thumbnail-image.jpg')

    def __str__(self):
        return f"Event: {self.title} created by {self.creator}"

    def serialize(self):
        return {
            "id": self.id,
            "creator": self.creator.username,
            "title": self.title,
            "description": self.description,
            "date": self.date.strftime("%b %d %Y, %I:%M %p"),
            "event_type": self.event_type,
            "location": self.location,
            "online_platform": self.online_platform,
            "online_url": self.online_url,
            "ticket_price": self.ticket_price,
            "ticket_quantity": self.ticket_quantity,
            "thumbnail": self.thumbnail.url
        }

    def clean(self):
        if self.event_type == 'physical' and not self.location:
            raise ValidationError('Location is required for physical events')
        elif self.event_type == 'online' and not self.online_url:
            raise ValidationError('Online URL is required for online events')


class Wallet(models.Model):
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    balance = models.IntegerField(default=0,)

    def __str__(self):
        return f"Wallet owned by {self.owner} has available balance: {self.balance}"


class Ticket(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    event = models.ForeignKey(Event, on_delete=models.CASCADE)
    ticket_file = models.FileField(upload_to='tickets/', blank=True, null=True)
    purchase_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Ticket for {self.event} purchased by {self.user} on {self.purchase_date}"
