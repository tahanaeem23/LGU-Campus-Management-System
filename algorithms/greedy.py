"""Greedy Best-First Search using straight-line distance to the goal.

It selects the frontier node with the smallest heuristic h(n). It is
heuristic-guided but is NOT guaranteed to find the least-cost route.
"""
import heapq, math
from graph.graph import Graph
from algorithms.bfs import _reconstruct_path, _path_weights

def _heuristic(graph, node, goal):
    x1,y1=graph.get_location(node).coords; x2,y2=graph.get_location(goal).coords
    return math.hypot(x2-x1,y2-y1)

def greedy_best_first(graph: Graph, start: str, goal: str) -> dict:
    graph._require_location(start); graph._require_location(goal)
    frontier=[(_heuristic(graph,start,goal),start)]; parent={start:None}
    discovered={start}; visited=[]
    while frontier:
        _,node=heapq.heappop(frontier); visited.append(node)
        if node==goal: break
        for nxt in sorted(graph.get_neighbors(node)):
            if nxt not in discovered:
                discovered.add(nxt); parent[nxt]=node
                heapq.heappush(frontier,(_heuristic(graph,nxt,goal),nxt))
    if goal not in parent: raise ValueError(f"No path found between '{start}' and '{goal}'.")
    path=_reconstruct_path(parent,start,goal); dist,t=_path_weights(graph,path)
    return {"path":path,"cost":dist,"total_dist":dist,"total_time":t,"visited_order":visited}
