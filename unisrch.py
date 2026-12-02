graph = {
    'A': ['B','C'],
    'B': ['D','E'],
    'C': ['F'],
    'D': [],
    'E': ['F'],
    'F': []
}

def search(start,goal,bfs):
    q = [[start]]

    while q:
        path = q.pop(0) if bfs else q.pop()
        node = path[-1]

        if node == goal:
            return path

        nodes = graph[node]

        if not bfs:
            nodes = nodes[::-1]

        for n in nodes:
            if n not in path:
                q.append(path+[n])

def dls(path,goal,depth):
    if path[-1] == goal:
        return path

    if depth > 0:
        for n in graph[path[-1]]:
            if n not in path:
                r = dls(path+[n],goal,depth-1)
                if r:
                    return r

def iddfs(start,goal):
    for d in range(len(graph)):
        r = dls([start],goal,d)
        if r:
            return r

print("BFS:", search('A','F',True))
print("DFS:", search('A','F',False))
print("IDDFS:", iddfs('A','F'))