import heapq


def prims(n:int,adj:list[list[tuple[int,int]]])->tuple[int, list[tuple[int, int, int]]]:
    visited= [False] * n
    min_heap=[(0,0,-1)]
    total=0
    mst=[]

    while min_heap:
        w,u,p=heapq.heappop(min_heap)
        if visited[u]:
            continue
        visited[u]=True
        total+=w
        if p!=-1:
            mst.append((p,u,w))
        for v,weight in adj[u]:
            if not visited[v]:
                heapq.heappush(min_heap, (weight, v, u))

    if len(mst) != n - 1:
        raise ValueError("graph is not connected")
    return total, mst
