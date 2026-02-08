import sys
import heapq
from collections import defaultdict, deque
from bisect import bisect_left, bisect_right
import math


def binary_search(arr, target):
    """Perform binary search on a sorted array."""
    index = bisect_left(arr, target)
    if index != len(arr) and arr[index] == target:
        return index
    return -1


def prefix_sum(arr):
    """Calculate prefix sums of an array."""
    prefix = [0] * (len(arr) + 1)
    for i in range(len(arr)):
        prefix[i + 1] = prefix[i] + arr[i]
    return prefix


def diffirence_array(arr):
    """Create a difference array from the given array."""
    diff = [0] * (len(arr) + 1)
    for i in range(len(arr)):
        diff[i] = arr[i] - (arr[i - 1] if i > 0 else 0)
    return diff


def knapsack(weights, values, capacity):
    dp = [0] * (capacity + 1)
    for i in range(len(weights)):
        for w in range(capacity, weights[i] - 1, -1):
            dp[w] = max(dp[w], dp[w - weights[i]] + values[i])
    return dp[capacity]


def lis(a):
    dp = []
    for x in a:
        pos = bisect_left(dp, x)
        if pos == len(dp):
            dp.append(x)
        else:
            dp[pos] = x
    return len(dp)


def dijkstra(graph, start):
    inf = float('inf')
    dist = {node: inf for node in graph}
    dist[start] = 0
    pq = [(0, start)]
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist[u]:
            continue
        for v, w in graph[u].items():
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                heapq.heappush(pq, (dist[v], v))
    return dist


def dfs(graph, start, visited=None):
    if visited is None:
        visited = set()
    visited.add(start)
    for neighbor in graph[start]:
        if neighbor not in visited:
            dfs(graph, neighbor, visited)
    return visited
