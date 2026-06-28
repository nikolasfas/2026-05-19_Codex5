import copy
import math

import networkx as nx

from database.DAO import DAO


class Model:
    def __init__(self):
        self._tracks = []
        self._idMapT = {}
        self._graph = nx.DiGraph()

    def handlePath(self, trackId, L):

        start = self._idMapT[trackId]
        parziale = [start]

        self._bestPath = []
        self._bestValue = 0

        self._ricorsione(parziale, L, 0, 0)

        return self._bestPath, self._bestValue


    def _ricorsione(self, parziale, L, currentWeight, totWeight):

        if len(parziale) <= L+1:

            if len(parziale) > len(self._bestPath):
                self._bestPath = copy.deepcopy(parziale)
                self._bestValue = totWeight
            elif len(parziale) == len(self._bestPath):
                if totWeight > self._bestValue:
                    self._bestValue = totWeight
                    self._bestPath = copy.deepcopy(parziale)

            for successor in self._graph.successors((parziale[-1])):
                if successor not in parziale:

                    newWeight = self._graph[parziale[-1]][successor]['weight']
                    if newWeight >= currentWeight:

                        if len(successor.Customers) <= len(parziale[-1].Customers):

                            parziale.append(successor)
                            self._ricorsione(parziale, L, newWeight, totWeight + newWeight)
                            parziale.pop()

    def getMaxInfluence(self):
        nodesWInfluence = []

        for node in self._graph.nodes:
            totI = 0
            totO = 0
            for u, v, data in self._graph.in_edges(node, data=True):
                totI += data['weight']
            for u, v, data in self._graph.out_edges(node, data=True):
                totO += data['weight']

            influnece = totO - totI
            nodesWInfluence.append((node, influnece))

        return max(nodesWInfluence, key=lambda x: x[1])


    def getAllPlaylists(self):
        playlists = DAO.getAllPlylists()
        return playlists

    def getWeight(self, n1, n2):
        return self._graph[n1][n2]['weight']

    def getHeavyEdges(self):
        edges = list(self._graph.edges(data=True))
        edges.sort(key=lambda x: x[2]["weight"], reverse=True)
        top5 = edges[:5]
        return top5

    def getMostSold(self):

        nodes = list(self._graph.nodes)
        nodes.sort(key=lambda x: len(x.Customers), reverse=True)
        return nodes[:5]

    def getGraphDetails(self):
        nodes = self._graph.nodes
        edges = self._graph.edges
        return nodes, edges

    def buildGraph(self, PlaylistId, S):
        self._graph.clear()
        self._idMapT.clear()
        self._tracks.clear()

        self._tracks = DAO.getAllTracks(PlaylistId, S)
        for track in self._tracks:
            self._idMapT[track.TrackId] = track

            clients = DAO.getClients4Track(track.TrackId)
            track.Customers.update(clients)

        self._graph.add_nodes_from(self._tracks)

        nodes = list(self._graph.nodes)
        for i in range(len(nodes)):
            n1 = nodes[i]
            c1 = n1.Customers

            for j in range(i+1, len(nodes)):
                n2 = nodes[j]
                c2 = n2.Customers

                commonC = c1 & c2
                if len(commonC) >=1:

                    t1 = n1.Milliseconds
                    t2 = n2.Milliseconds
                    if t1 < t2:
                        self._graph.add_edge(n1, n2, weight = len(commonC))
                        if n1.AlbumId == n2.AlbumId:
                            self._graph[n1][n2]['weight'] += 2
                    elif t1 > t2:
                        self._graph.add_edge(n2, n1, weight = len(commonC))
                        if n1.AlbumId == n2.AlbumId:
                            self._graph[n2][n1]['weight'] += 2
                    else:
                        self._graph.add_edge(n1, n2, weight=len(commonC))
                        self._graph.add_edge(n2, n1, weight=len(commonC))
                        if n1.AlbumId == n2.AlbumId:
                            self._graph[n2][n1]['weight'] += 2
                            self._graph[n1][n2]['weight'] += 2

