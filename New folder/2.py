from collections import defaultdict

finp = open("GHH.INP", 'r')
fout = open("GHH.OUT", 'w')

tree = defaultdict(list)
z = [int(i) for i in finp.readline().split()]
n = z[0]
q = z[1]
a = [int(i) for i in finp.readline().split()]
print(a)

c = []
for i in range(n-1):
    d = [int(j) for j in finp.readline().split()]
    c.append(d)
    # print(d)
b = [int(i) for i in finp.readline().split()]
# e = defaultdict(list)
c.sort()
# print(c)
for i in c:
    # print(i)
    tree[i[0]].append(i[1])
    tree[i[1]].append(i[0])

print(tree)

snt = [True]*10**6
snt_list = []
snt[0] = snt[1] = False
for i in range(2, 10**6):
    if snt[i]:
        snt_list.append(i)
        for j in range(i*i, 10**6, i):
            snt[j] = False


def thua_snt(x, prime_list=snt_list):
    temp = x
    d = defaultdict(int)
    s = 1
    for p in snt_list:
        if p*p > temp:
            break
        if temp % p == 0:
            cnt = 0
            while temp % p == 0:
                cnt += 1
                temp //= p
            d[p] = cnt
    if temp > 1:
        d[temp] += 1
    for p in d:
        if x > 1:
            s *= d[p] + 1
    print(d)
    return s


thua_so_nt = []
for i in range(n):
    thua_so_nt.append(thua_snt(a[i]))
print(thua_so_nt)

answers = [0] * (n + 1)
MOD = 10**9 + 7

visited = set()
answers = [0] * (n + 1)


def dfs(node, parent, thua_so_nt, graph, visited):
    if node not in visited:
        print("-----")
        visited.add(node)
        # print(thua_so_nt[node-1], node)
        smi = thua_so_nt[node-1]
        print("a", node, smi)
        for nb in graph[node]:
            if nb != parent:
                print("b", nb)
                si = dfs(nb, node, thua_so_nt, graph, visited)
                print(si)
                smi += si
            print("c", smi)
        answers[node] = smi % MOD
        return smi


# print(x, dfs(x,graph,visited,sm))
sm = dfs(1, 0, thua_so_nt, tree, visited)
print(sm)

print(answers)


'''
def p(x, graph):
    visited = set()

    def dfs(node, parent, thua_so_nt, graph, visited):
        if node not in visited:
            print("-----")
            visited.add(node)
            # print(thua_so_nt[node-1], node)
            smi = thua_so_nt[node-1]
            print("a", node, smi)
            for nb in graph[node]:
                if nb != parent:
                    print("b", nb)
                    si = dfs(nb, node, thua_so_nt, graph, visited)
                    print(si)
                    smi += si
                print("c", smi)
            return smi
        # print(x, dfs(x,graph,visited,sm))
        sm = dfs(x, 0, graph, visited) + 1
        return sm


print(p(1, tree))
'''
# print(thua_snt(56))


'''
n = 6
q = 5
a = [2,1,3,4,2,4]
b = [1,2,3,4,5]
tree = {1:[2,3],2:[4,5],3:[6],4:[],5:[],6:[]}


snt = [True]*10**6
snt_list = []
snt[0] = snt[1] = False
for i in range(2, 10**6):
    if snt[i]:
        snt_list.append(i)
        for j in range(i*i, 10**6, i):
            snt[j] = False


def thua_snt(x):
    temp = x
    d = defaultdict()
    s = 1
    for i in snt_list:
        if i*i > x:
            break
        if temp % i == 0:
            cnt = 0
            while temp % i == 0:
                cnt += 1
                temp //= i
            d[i] = cnt
    for i in d:
        s *= d[i] + 1
    return s


r = []


def p(x, graph, r):
    visited = set()
    sm = 1

    def dfs(node, graph, visited, sm):
        if node not in visited:
            # print("-----")
            visited.add(node)
            # print(a[node])
            sm *= a[node-1]
            # print("a",node, sm)
            for nb in graph[node]:
                # print("b",nb)
                sm = dfs(nb, graph, visited, sm)
                # print("c",sm)
            return sm
    # print(x, dfs(x,graph,visited,sm))
    sm = dfs(x, graph, visited, sm)
    return sm


# print(thua_snt(p(6, tree, r)))

for i in b:
    y = p(i, tree, r)
    if snt[y]:
        r.append(2)
    else:
        r.append(thua_snt(y))

rs = " ".join([str(i) for i in r])
fout.write(rs + "\n")
fout.close()
finp.close()
'''
