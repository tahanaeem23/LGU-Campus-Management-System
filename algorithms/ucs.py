"""Uniform Cost Search (UCS) for a weighted campus graph.

UCS expands the frontier node with the lowest accumulated path cost g(n).
With non-negative edge weights it returns an optimal least-cost path.
Time: O((V+E) log V), Space: O(V).
"""
import heapq
from graph.graph import Graph
from algorithms.bfs import _reconstruct_path, _path_weights

def ucs(graph: Graph, start: str, goal: str, weight: str = "distance") -> dict:
    graph._require_location(start); graph._require_location(goal)
    if weight not in ("distance", "time"):
        raise ValueError("weight must be 'distance' or 'time'.")
    frontier=[(0.0,start)]; costs={start:0.0}; parent={start:None}; visited=[]
    while frontier:
        cost,node=heapq.heappop(frontier)
        if cost != costs.get(node): continue
        visited.append(node)
        if node == goal: break
        for nxt,edge in graph.get_neighbors(node).items():
            new_cost=cost+float(edge[weight])
            if new_cost < costs.get(nxt,float("inf")):
                costs[nxt]=new_cost; parent[nxt]=node
                heapq.heappush(frontier,(new_cost,nxt))
    if goal not in costs: raise ValueError(f"No path found between '{start}' and '{goal}'.")
    path=_reconstruct_path(parent,start,goal); dist,t=_path_weights(graph,path)
    return {"path":path,"cost":costs[goal],"total_dist":dist,"total_time":t,"visited_order":visited}
