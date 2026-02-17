from django.shortcuts import render
from .models import Headline, Localnews, Event, Politics

def base(request):
    context ={
        'headlines': Headline.objects.all(),
        'localnews': Localnews.objects.all(),
        'events': Event.objects.all(),
        'politics': Politics.objects.all(),
    }
    return render(request, 'base.html', context)