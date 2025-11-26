from django.shortcuts import render, redirect
from .forms import RouteForm, NthNodeSearchForm, AirportQueryForm, ShortestPathForm
from .utils import nth_node, longest_outgoing_route, shortest_path_dijkstra

def add_route(request):
    if request.method == 'POST':
        form = RouteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('flight_routes:add_route')
    else:
        form = RouteForm()
    return render(request, 'flight_routes/add_route.html', {'form': form})


# Q1 view
def nth_node_search(request):
    result = None
    if request.method == 'POST':
        form = NthNodeSearchForm(request.POST)
        if form.is_valid():
            start = form.cleaned_data['start_airport']
            direction = form.cleaned_data['direction']
            n = form.cleaned_data['n']
            result = nth_node(start, direction, n)
    else:
        form = NthNodeSearchForm()
    return render(request, 'flight_routes/nth_node_search.html', {'form': form, 'result': result})


# Q2 view
def longest_routes_view(request):
    longest = None
    if request.method == 'POST':
        form = AirportQueryForm(request.POST)
        if form.is_valid():
            airport = form.cleaned_data['airport']
            longest = longest_outgoing_route(airport)
    else:
        form = AirportQueryForm()
    return render(request, 'flight_routes/longest_routes.html', {'form': form, 'longest': longest})


# Q3 view
def shortest_path_view(request):
    result = None
    if request.method == 'POST':
        form = ShortestPathForm(request.POST)
        if form.is_valid():
            source = form.cleaned_data['source']
            target = form.cleaned_data['target']
            total, path = shortest_path_dijkstra(source, target)
            result = {'total': total, 'path': path}
    else:
        form = ShortestPathForm()
    return render(request, 'flight_routes/shortest_path.html', {'form': form, 'result': result})

