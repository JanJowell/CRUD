from django.contrib import admin
from .models import Event, Ticket, Organizer, Booking

admin.site.register(Event)
admin.site.register(Ticket)
admin.site.register(Organizer)
admin.site.register(Booking)