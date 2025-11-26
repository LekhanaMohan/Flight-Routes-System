from collections import defaultdict
import heapq
from .models import Route, Airport

def get_route_by_position(origin, position):
    try:
        return origin.outgoing_routes.get(position=position)
    except Route.DoesNotExist:
        return None

# Q1: 
def nth_node(start_airport, direction, n):
    current = start_airport
    steps = 0
    while steps < n:
        route = get_route_by_position(current, direction)
        if not route:
            return None
        current = route.destination
        steps += 1
    return current

# Q2: 
def longest_outgoing_route(airport):
    routes = list(airport.outgoing_routes.all())
    if not routes:
        return None
    return max(routes, key=lambda r: r.duration)

# Q3:
def shortest_path_dijkstra(source_airport, target_airport):
    adjacency = defaultdict(list)

    for r in Route.objects.select_related('origin', 'destination').all():
        adjacency[r.origin.id].append((r.destination.id, r.duration))

    INF = float('inf')
    dist = {source_airport.id: 0.0}
    prev = {}
    heap = [(0.0, source_airport.id)]

    while heap:
        d, node = heapq.heappop(heap)
        if d > dist.get(node, INF):
            continue
        if node == target_airport.id:
            break
        for neighbor, weight in adjacency.get(node, []):
            nd = d + weight
            if nd < dist.get(neighbor, INF):
                dist[neighbor] = nd
                prev[neighbor] = node
                heapq.heappush(heap, (nd, neighbor))

    if target_airport.id not in dist:
        return None, []


    path_ids = []
    cur = target_airport.id
    while cur != source_airport.id:
        path_ids.append(cur)
        cur = prev[cur]
    path_ids.append(source_airport.id)
    path_ids.reverse()

    airport_map = Airport.objects.in_bulk(path_ids)
    path_airports = [airport_map[i] for i in path_ids]
    return dist[target_airport.id], path_airports
