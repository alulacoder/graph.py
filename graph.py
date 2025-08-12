# class Graph:
#     def __init__(self, n):
#         self.n = n
#         self.adj = [[]*n for i in range(n)]

#     def createEdge(self, x, y):
#         self.adj[x-1].append(y-1)
#         self.adj[y-1].append(x-1)

#     def BFS(self, source):
#         visited = [False]*self.n
#         res =  []

#         queue = []
#         queue.append(source)
#         visited[source] = True

#         while len(queue) > 0:
#             s = queue.pop(0)
#             res.append(s)

#             for node in self.adj[s]:
#                 if visited[node] == False:
#                     queue.append(node)
#                     visited[node] = True
        
#         return res
    


# graph = Graph(4)
# graph.createEdge(3,4)
# graph.createEdge(1,3)
# graph.createEdge(2,4)

# print(graph.BFS(0))

class graph:
    def __init__(self, n):
        self.n = n
        self.adj = [[]*n for i in range(n)]

    def createEdge(self, x, y):
        self.adj[x-1].append(y-1)
        self.adj[y-1].append(x-1)

    def DFS_Util(self, src, visited, res):
        res.append(src)
        visited[src] = True

        for node in self.adj[src]:
            if visited[node] == False:
                self.DFS_Util(node, visited, res)

    def DFS(self, src):
        visited = [False] * self.n
        res =  []
        self.DFS_Util(src, visited, res)
        return res
    

# n = int(input("Enter the number of nodes you want - "))
# g = graph(n)

# m = int(input("Enter the number of edges you want - "))
# for i in range(m):
#     x, y = map(int, list(input().split()))
#     g.createEdge(x,y)

graph = graph(4)
graph.createEdge(3,4)
graph.createEdge(1,3)
graph.createEdge(2,4)

print(graph.DFS(0))


# result = g.DFS(0)
# print(result)



