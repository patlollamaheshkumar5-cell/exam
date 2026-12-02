q = [[(0,0)]]
visited = {(0,0)}

while q:
    path = q.pop(0)
    a,b = path[-1]

    if 2 in (a,b):
        print(path)
        break

    x = min(a,3-b)
    y = min(b,4-a)

    moves = [(4,b), (a,3), (0,b), (a,0),
             (a-x,b+x), (a+y,b-y)]

    for m in moves:
        if m not in visited:
            visited.add(m)
            q.append(path+[m])