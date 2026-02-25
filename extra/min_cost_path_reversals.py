from collections import defaultdict, deque
import heapq
from typing import List, Tuple


class Solution:
    def minimumCost(self, n: int, edges: List[List[int]]) -> int:
        graph = defaultdict(list)
        
        for u, v in edges:
           
            graph[u].append((v, 0))
            
            graph[v].append((u, 1))
        
        # Dijkstra's algorithm
        dist = [float('inf')] * (n + 1)
        dist[1] = 0
        
        pq = [(0, 1)] 
        
        while pq:
            cost, node = heapq.heappop(pq)
            
            if cost > dist[node]:
                continue
            
            if node == n:
                return cost
            
            for neighbor, edge_cost in graph[node]:
                new_cost = cost + edge_cost
                
                if new_cost < dist[neighbor]:
                    dist[neighbor] = new_cost
                    heapq.heappush(pq, (new_cost, neighbor))
        
        return dist[n]


class SolutionBFS:
    
    def minimumCost(self, n: int, edges: List[List[int]]) -> int:
\
        graph = defaultdict(list)
        
        for u, v in edges:
            graph[u].append((v, 0))  
            graph[v].append((u, 1))  
        
        dist = [float('inf')] * (n + 1)
        dist[1] = 0
        
        dq = deque([(1, 0)])  
        
        while dq:
            node, cost = dq.popleft()
            
            if cost > dist[node]:
                continue
            
            for neighbor, edge_cost in graph[node]:
                new_cost = cost + edge_cost
                
                if new_cost < dist[neighbor]:
                    dist[neighbor] = new_cost
                    
                    if edge_cost == 0:
                        dq.appendleft((neighbor, new_cost))
                    else:
                        dq.append((neighbor, new_cost))
        
        return dist[n]


# Test cases
def test():
    sol = Solution()
    
    # Test case 1: All edges in correct direction
    n = 4
    edges = [[1, 2], [2, 3], [3, 4]]
    result = sol.minimumCost(n, edges)
    print(f"Test 1: n={n}, edges={edges}")
    print(f"Expected: 0, Got: {result}")
    print()
    
    # Test case 2: Need one reversal
    n = 3
    edges = [[2, 1], [2, 3], [3, 1]]
    result = sol.minimumCost(n, edges)
    print(f"Test 2: n={n}, edges={edges}")
    print(f"Expected: 1, Got: {result}")
    print()
    
    # Test case 3: More complex graph
    n = 5
    edges = [[1, 2], [2, 3], [4, 5], [1, 4]]
    result = sol.minimumCost(n, edges)
    print(f"Test 3: n={n}, edges={edges}")
    print(f"Result: {result}")
    print()
    
    # Test case 4: All edges reversed
    n = 4
    edges = [[4, 3], [3, 2], [2, 1]]
    result = sol.minimumCost(n, edges)
    print(f"Test 4: n={n}, edges={edges}")
    print(f"Expected: 3, Got: {result}")
    print()
    
    # Test BFS solution
    sol_bfs = SolutionBFS()
    result_bfs = sol_bfs.minimumCost(4, [[1, 2], [2, 3], [3, 4]])
    print(f"BFS Solution Test: {result_bfs}")


if __name__ == "__main__":
    test()
