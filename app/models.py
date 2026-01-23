from django.db import models
from django.urls import reverse
from django.conf import settings

class Organizer(models.Model):
    organizer_name = models.CharField(max_length=100)
    contact_number = models.CharField(max_length=100)

class Ticket(models.Model):
    event_id = models.ForeignKey("Event", on_delete=models.CASCADE)
    ticket_type = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    quantity = models.IntegerField()

class Event(models.Model):
    title = models.CharField(max_length=100)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    description = models.TextField()
    ticket_price = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.TextField()
    event_date = models.DateTimeField()
    location = models.TextField()
    organizer = models.ForeignKey("Organizer", on_delete=models.CASCADE)

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("event_detail", kwargs={"pk": self.pk})

class Booking(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    ticket = models.ManyToManyField(Ticket)
    quantity = models.IntegerField()
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    booking_date = models.DateTimeField()
