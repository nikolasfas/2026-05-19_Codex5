from model.model import Model

myModel = Model()
myModel.buildGraph(1, 2)
nodes, edges = myModel.getGraphDetails()
print(len(nodes))
print(len(edges))

best5Sold = myModel.getMostSold()
for n in best5Sold:
    print(f"{n}: {len(n.Customers)}")

top5Edges = myModel.getHeavyEdges()
for u, v, data in top5Edges:
    print(f"{u} --> {v}: {data['weight']}")

maxinfluence = myModel.getMaxInfluence()
print(f"{maxinfluence[0]}: {maxinfluence[1]}")

bestpath, bestValue = myModel.handlePath(2, 4)
print(f"Cammino ottimo di peso totale. {bestValue}")
for i in range(len(bestpath)-1):
    n1 = bestpath[i]
    n2 = bestpath[i+1]
    weight = myModel.getWeight(n1, n2)

    print(f"{n1} --> {n2} --> {weight}")