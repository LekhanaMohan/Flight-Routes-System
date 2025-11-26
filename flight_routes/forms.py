from django import forms
from .models import Airport, Route

class RouteForm(forms.ModelForm):
    class Meta:
        model = Route
        fields = ['origin', 'destination', 'position', 'duration']


# Q1: Nth node search form
class NthNodeSearchForm(forms.Form):
    start_airport = forms.ModelChoiceField(queryset=Airport.objects.all())
    direction = forms.ChoiceField(choices=(('left','Left'),('right','Right')))
    n = forms.IntegerField(min_value=1)


# Q2: choose an airport to find longest outgoing route
class AirportQueryForm(forms.Form):
    airport = forms.ModelChoiceField(queryset=Airport.objects.all())


# Q3: shortest path form (Dijkstra)
class ShortestPathForm(forms.Form):
    source = forms.ModelChoiceField(queryset=Airport.objects.all())
    target = forms.ModelChoiceField(queryset=Airport.objects.all())
