from django.urls import path
from .views import HomePageView, AboutPageView, EventListView, EventDetailView, EventCreateView, EventUpdateView, EventDeleteView

urlpatterns = [
    path('', HomePageView.as_view(), name='home'),
    path('about/', AboutPageView.as_view(), name='about'),
    path('event/', EventListView.as_view(), name='event'),
    path('event/<int:pk>', EventDetailView.as_view(), name='event_detail'),
    path('blog/create', EventCreateView.as_view(), name='event_create'),
    path('event/<int:pk>/edit', EventUpdateView.as_view(), name='event_update'),
    path('event/<int:pk>/delete', EventDeleteView.as_view(), name='event_delete'),
]