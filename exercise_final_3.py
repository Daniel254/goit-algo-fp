import heapq

import networkx as nx
import matplotlib.pyplot as plt


# Створення власного вагового графа з більшою кількістю вершин та ребер
G = nx.Graph()
# Додаємо вершини та ребра з вагами
G.add_edge("A", "B", weight=7)
G.add_edge("A", "C", weight=9)
G.add_edge("A", "F", weight=14)
G.add_edge("B", "C", weight=10)
G.add_edge("B", "D", weight=15)
G.add_edge("C", "D", weight=11)
G.add_edge("C", "F", weight=2)
G.add_edge("D", "E", weight=6)
G.add_edge("E", "F", weight=9)


# Реалізація алгоритму Дейкстри
def dijkstra(graph, start):
    shortest_paths = {vertex: float('infinity') for vertex in graph}
    shortest_paths[start] = 0
    priority_queue = [(0, start)]
    visited = set()
    
    while priority_queue:
        current_distance, current_vertex = heapq.heappop(priority_queue)
        
        if current_vertex in visited:
            continue
        
        visited.add(current_vertex)
        
        for neighbor in graph.neighbors(current_vertex):
            weight = graph[current_vertex][neighbor]['weight']
            
            distance = current_distance + weight
            
            if distance < shortest_paths[neighbor]:
                shortest_paths[neighbor] = distance
                heapq.heappush(priority_queue, (distance, neighbor))
    
    return shortest_paths


if __name__ == '__main__':
    # Використання алгоритму Дейкстри
    start_vertex = "A"
    shortest_paths = dijkstra(G, start_vertex)
    
    print(f"Найкоротші шляхи від вершини '{start_vertex}':")
    for vertex, distance in sorted(shortest_paths.items()):
        print(f"  {start_vertex} -> {vertex}: {distance}")

    # Візуалізація графа
    plt.figure(figsize=(10, 8))
    pos = nx.spring_layout(G, seed=42)  # Фіксований seed для консистентного відображення
    nx.draw_networkx_nodes(G, pos, node_size=700, node_color='lightblue')
    nx.draw_networkx_edges(G, pos, width=2)
    edge_labels = nx.get_edge_attributes(G, 'weight')
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels)
    nx.draw_networkx_labels(G, pos, font_size=20, font_family="sans-serif")
    
    plt.title(f"Граф з найкоротшими шляхами від вершини '{start_vertex}'")
    plt.axis("off")
    plt.tight_layout()
    plt.show()
