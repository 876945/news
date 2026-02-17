from django.contrib import admin
from .models import Headline, Localnews, Event, Politics

admin.site.register(Headline)
admin.site.register(Localnews)
admin.site.register(Event)
admin.site.register(Politics)

