def valid(m,c):
    return (0 <= m <= 3 and 0 <= c <= 3
            and (m == 0 or m >= c)
            and (m == 3 or c >= m))

q = [[(3,3,0)]]
visited = {(3,3,0)}
moves = [(1,0),(2,0),(0,1),(0,2),(1,1)]

while q:
    path = q.pop(0)
    m,c,b = path[-1]

    if (m,c,b) == (0,0,1):
        print(path)
        break

    d = 1 if b == 1 else -1

    for x,y in moves:
        nm,nc = m+d*x, c+d*y
        state = (nm,nc,1-b)

        if valid(nm,nc) and state not in visited:
            visited.add(state)
            q.append(path+[state])