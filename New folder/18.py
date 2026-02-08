import sys
from collections import defaultdict

sys.setrecursionlimit(10**6)
MOD = 10**9 + 7


def sieve(n):
    primes = [True] * (n + 1)
    primes[0] = primes[1] = False
    for i in range(2, int(n**0.5) + 1):
        if primes[i]:
            for j in range(i * i, n + 1, i):
                primes[j] = False
    prime_list = [i for i, is_prime in enumerate(primes) if is_prime]
    return prime_list


def prime_factorize(n, prime_list):
    factors = defaultdict(int)
    temp_n = n
    for p in prime_list:
        if p * p > temp_n:
            break
        if temp_n % p == 0:
            count = 0
            while temp_n % p == 0:
                count += 1
                temp_n //= p
            factors[p] = count
    if temp_n > 1:
        factors[temp_n] += 1
    return factors


print(prime_factorize(2, sieve(10**6)))


def dfs(u, parent, adj, alpha_factors, answers, prime_list):
    # Khởi tạo số mũ của cây con u bằng số mũ của chính đỉnh u
    subtree_exponents_u = alpha_factors[u]

    # Đệ quy cho các con và hợp nhất kết quả
    for v in adj[u]:
        if v != parent:
            subtree_exponents_v = dfs(
                v, u, adj, alpha_factors, answers, prime_list)

            print(
                f"Subtree exponents at node {v}: {dict(subtree_exponents_v)}")

            # Hợp nhất kết quả của v vào u
            for prime, exponent in subtree_exponents_v.items():
                subtree_exponents_u[prime] += exponent
                print(
                    f"After merging, subtree exponents at node {u}: {dict(subtree_exponents_u)}")

    # Tính toán kết quả cho u
    result = 1
    for exponent in subtree_exponents_u.values():
        result = (result * (exponent + 1)) % MOD
    answers[u] = result

    return subtree_exponents_u


def main():
    finp = open("GHH.INP", 'r')
    fout = open("GHH.OUT", 'w')

    N_str, Q_str = finp.readline().split()
    N = int(N_str)
    Q = int(Q_str)

    alpha = list(map(int, finp.readline().split()))
    alpha.insert(0, 0)
    print(alpha)

    adj = defaultdict(list)
    edges = []
    for _ in range(N - 1):
        u, v = map(int, finp.readline().split())
        adj[u].append(v)
        adj[v].append(u)
    print(f"Adjacency list: {dict(adj)}")

    queries = list(map(int, finp.readline().split()))

    finp.close()

    max_alpha = max(alpha)
    prime_list = sieve(max_alpha)

    alpha_factors = [defaultdict(int) for _ in range(N + 1)]
    for i in range(1, N + 1):
        alpha_factors[i] = prime_factorize(alpha[i], prime_list)
    print(f"Alpha factors: {[dict(f) for f in alpha_factors]}")

    answers = [0] * (N + 1)

    dfs(1, 0, adj, alpha_factors, answers, prime_list)

    result_str = []
    for q in queries:
        result_str.append(str(answers[q]))

    fout.write(" ".join(result_str))
    fout.close()


if __name__ == "__main__":
    main()
