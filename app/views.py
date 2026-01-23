from django.shortcuts import render
from django.views.generic import TemplateView, ListView, DetailView
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.contrib.auth import get_user_model
from .models import Event, Organizer
from django.urls import reverse_lazy
from django.db.models import Sum
User = get_user_model()

class HomePageView(TemplateView):
    template_name = 'app/home.html'

class AboutPageView(TemplateView):
    template_name = 'app/about.html'

class EventListView(ListView):
    model = Event
    context_object_name = 'events'
    template_name = 'app/event_list.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        query = self.request.GET.get('q', '')
        if query:
            filtered_events = Event.objects.filter(title__icontains=query).order_by('-event_date')
        else:
            filtered_events = Event.objects.all().order_by('-event_date')
        context['events'] = filtered_events
        context['total_events'] = Event.objects.count()
        context['total_organizers'] = Organizer.objects.count()
        context['total_users'] = User.objects.count()
        context['sum_event_price'] = filtered_events.aggregate(Sum('ticket_price'))['ticket_price__sum'] or 0
        return context

class EventDetailView(DetailView):
    model = Event
    context_object_name = 'event'
    template_name = 'app/event_detail.html'

class EventCreateView(CreateView):
    model = Event
    fields = ['title','organizer','user','description','location','event_date','ticket_price','status']
    template_name = 'app/event_create.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['users'] = User.objects.all()
        context['organizers'] = Organizer.objects.all()
        return context

class EventUpdateView(UpdateView):
    model = Event
    fields = ['title','organizer','description','location','event_date','ticket_price','status']
    template_name = 'app/event_update.html'

class EventDeleteView(DeleteView):
    model = Event
    template_name = 'app/event_delete.html'
    success_url = reverse_lazy('event')