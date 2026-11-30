import heapq
from math import inf

def dijkstra(n:int,adj:list[list[tuple[int,int]]],start:int)->tuple[list[float],list[int]]:
    dist = [inf] * n
    parent=[-1]*n
    dist[start]=0
    min_heap=[(0,start)]
    while min_heap:
        d,u=heapq.heappop(min_heap)
        if d>dist[u]:
            continue
        for v,weight in adj[u]:
            new_dist=d+weight
            if new_dist<dist[v]:
                dist[v]=new_dist
                parent[v]=u
                heapq.heappush(min_heap,(new_dist,v))

    return dist,parent