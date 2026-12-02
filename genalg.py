import random

def fitness(s):
    return int(s,2)**2

pop = [''.join(random.choice('01') for _ in range(5))
       for i in range(6)]

for _ in range(20):
    pop.sort(key=fitness, reverse=True)
    new = pop[:2]

    while len(new) < 6:
        a = random.choice(pop[:3])
        b = random.choice(pop[:3])

        k = random.randint(1,4)
        child = a[:k] + b[k:]

        if random.random() < 0.1:
            i = random.randint(0,4)
            child = child[:i] + str(1-int(child[i])) + child[i+1:]

        new.append(child)

    pop = new

best = max(pop, key=fitness)

print("Chromosome:", best)
print("x:", int(best,2))
print("Fitness:", fitness(best))