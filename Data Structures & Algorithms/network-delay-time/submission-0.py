class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        graph=defaultdict(list)

        visited=set()
        for u,v,weight in times:
            graph[u].append([v,weight])
        delay=0
        heap=[[0,k]]

        while heap:
            distance,node=heapq.heappop(heap)
            if node in visited:
                continue 
            visited.add(node)
            delay=max(delay,distance)

            for neighbour,weight in graph[node]:
                if neighbour not in visited:
                    heapq.heappush(heap,(distance+weight,neighbour))
        return delay if len(visited)==n else -1