from django.urls import path
from . import views

app_name = 'flight_routes'

urlpatterns = [
    path('add-route/', views.add_route, name='add_route'),
    path('nth-node/', views.nth_node_search, name='nth_node'),
    path('longest-route/', views.longest_routes_view, name='longest_route'),
    path('shortest-path/', views.shortest_path_view, name='shortest_path'),
]
