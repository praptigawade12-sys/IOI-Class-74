class Graph:
    def __init__(self,vertices):
        self.V = vertices
        self.graph = []

    def add_edge(self,u,v,w):
        self.graph.append([u,v,w])

    def printArr(self, dist):
        print('Vertex Distance form Source')
        for i in range(self.V):
            print("{}\t\t{}".format(i, dist[i]))

    def BellmanFord(self, src):
        dist = [float("Inf")] * self.V
        dist[src] = 0

        for _ in range(self.V - 1):
            for u,v,w in self.graph:
                if dist[u] != float("Inf") and dist[u] + w < dist[v]:
                    dist[v] = dist[u] + w

        for u,v,w in self.graph:
            if dist[u] != float("Inf") and dist[u] + w < dist[v]:
                print("Graph contains negetive cycles")
                return
            
        self.printArr(dist)

g = Graph(5)

g.add_edge(0,1,-1)
g.add_edge(0,2,4)
g.add_edge(1,2,3)
g.add_edge(1,3,2)
g.add_edge(1,4,2)
g.add_edge(3,2,5)
g.add_edge(3,1,1)
g.add_edge(4,3,-3)

g.BellmanFord(0)