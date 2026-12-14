import heapq

class Solution:
    def shortestPath(self, n: int, edges: List[List[int]], src: int) -> Dict[int, int]:
        graph = {}
        for u in range(n):
            graph[u] = []
        
        for u, v, w in edges:
            graph[u].append((v, w))

        dist = {}
        for u in range(n):
            dist[u] = float('inf')
        dist[src] = 0

        heap = [(0, src)]
        while heap: 
            total_w, curr_v = heapq.heappop(heap)
            if total_w > dist[curr_v]:
                continue
            else: 
                for v, w in graph[curr_v]:
                    new_dist = w + total_w
                    if new_dist < dist[v]:
                        dist[v] = new_dist
                        heapq.heappush(heap, (new_dist, v))
        
        for u in range(n):
            if dist[u] == float('inf'):
                dist[u] = -1
        
        return dist

