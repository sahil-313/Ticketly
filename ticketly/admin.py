from django.contrib import admin
from .models import Interest, User, Event, Wallet, Ticket

# Register your models here.
admin.site.register(Interest)
admin.site.register(User)
admin.site.register(Event)
admin.site.register(Wallet)
admin.site.register(Ticket)
