
import heapq
import math
from typing import Dict, List, Optional, Tuple

INF = math.inf

N = 8
START_VERTEX = 1
EDGES: List[Tuple[int, int, int]] = [
    (1, 3, 7),
    (1, 4, 5),
    (1, 7, 10),
    (2, 5, 4),
    (3, 5, 3),
    (3, 7, 9),
    (4, 5, 6),
    (4, 6, 4),
    (5, 6, 3),
    (6, 8, 1),
    (7, 8, 6),
]


def build_adjacency_list(
    n: int, edges: List[Tuple[int, int, int]]
) -> Dict[int, List[Tuple[int, int]]]:
    """Будує списки суміжності для неорієнтованого зваженого графа."""
    adj: Dict[int, List[Tuple[int, int]]] = {v: [] for v in range(1, n + 1)}
    for u, v, w in edges:
        adj[u].append((v, w))
        adj[v].append((u, w))
    for u in adj:
        adj[u].sort()
    return adj


def extract_min_from_pq(
    pq: List[Tuple[float, int]], visited: set
) -> Tuple[Optional[int], float]:
    """Вилучає з черги з пріоритетами ще не опрацьовану вершину з мінімальною відстанню."""
    while pq:
        d, u = heapq.heappop(pq)
        if u not in visited:
            return u, d
    return None, INF


def dijkstra(
    adj: Dict[int, List[Tuple[int, int]]], start: int
) -> Tuple[Dict[int, int], Dict[int, float]]:
    """Знаходить найкоротші шляхи від стартової вершини до всіх інших за алгоритмом Дейкстри."""
    dist: Dict[int, float] = {v: INF for v in adj}
    pred: Dict[int, int] = {v: -1 for v in adj}
    dist[start] = 0
    pq: List[Tuple[float, int]] = [(0, start)]
    visited = set()

    print(f"=== АЛГОРИТМ ДЕЙКСТРИ (стартова вершина s = {start}) ===")
    step = 0

    while pq:
        u, cur_d = extract_min_from_pq(pq, visited)
        if u is None:
            break
        visited.add(u)
        step += 1
        print(f"\nКрок {step}: вилучено вершину u = {u} (dist[{u}] = {cur_d})")

        for v, w in adj[u]:
            if v in visited:
                continue
            if dist[v] > dist[u] + w:
                old = "∞" if dist[v] == INF else str(dist[v])
                dist[v] = dist[u] + w
                pred[v] = u
                heapq.heappush(pq, (dist[v], v))
                print(f"  Релаксація ({u} -> {v}): {old} -> {dist[v]}, pred[{v}] = {u}")
            else:
                print(f"  Перевірка ({u} -> {v}): {dist[v]} <= {dist[u] + w} (без змін)")

    return pred, dist


def restore_path(pred: Dict[int, int], start: int, target: int) -> List[int]:
    """Відновлює найкоротший шлях за масивом попередників."""
    path: List[int] = []
    cur = target
    while cur != -1:
        path.append(cur)
        if cur == start:
            break
        cur = pred[cur]
    path.reverse()
    return path


def print_dijkstra_table(
    n: int, start: int, pred: Dict[int, int], dist: Dict[int, float]
) -> None:
    """Виводить таблицю найкоротших шляхів та їхніх ваг."""
    print(f"\nТаблиця 6.2 — Найкоротші шляхи з вершини {start}:")
    print(f"{'З':>3} | {'У':>3} | {'Найкоротший шлях':<20} | {'Вага':>4}")
    print("-" * 40)
    for v in range(1, n + 1):
        if v == start:
            continue
        path_str = " -> ".join(map(str, restore_path(pred, start, v)))
        print(f"{start:>3} | {v:>3} | {path_str:<20} | {dist[v]:>4}")



def build_weight_matrix(n: int, edges: List[Tuple[int, int, int]]) -> List[List[float]]:
    """Будує вихідну матрицю ваг W = D(0)."""
    W: List[List[float]] = [[0 if i == j else INF for j in range(n)] for i in range(n)]
    for u, v, w in edges:
        W[u - 1][v - 1] = w
        W[v - 1][u - 1] = w
    return W


def print_matrix(matrix: List[List[float]], title: str) -> None:
    """Форматовано виводить матрицю відстаней."""
    n = len(matrix)
    print(f"\n{title}")
    header = "     " + "".join(f"{j:>4}" for j in range(1, n + 1))
    print(header)
    print("    " + "-" * (4 * n + 1))
    for i in range(n):
        row = "".join(
            f"{'∞':>4}" if matrix[i][j] == INF else f"{matrix[i][j]:>4}"
            for j in range(n)
        )
        print(f"{i + 1:>2} | {row}")


def floyd(W: List[List[float]]) -> List[List[float]]:
    """Знаходить найкоротші відстані між усіма парами вершин за алгоритмом Флойда."""
    n = len(W)
    D = [row[:] for row in W]

    print("\n=== АЛГОРИТМ ФЛОЙДА ===")
    print_matrix(D, "D(0) = W (вихідна матриця ваг):")

    for k in range(n):
        changed: List[str] = []
        for i in range(n):
            for j in range(n):
                if D[i][k] + D[k][j] < D[i][j]:
                    old = "∞" if D[i][j] == INF else str(D[i][j])
                    D[i][j] = D[i][k] + D[k][j]
                    if i < j:
                        changed.append(f"d[{i + 1},{j + 1}]: {old} -> {D[i][j]}")
        if changed:
            print_matrix(D, f"Ітерація k = {k + 1}, матриця D({k + 1}):")
            print("Оновлення (симетрично):", ", ".join(changed))
        else:
            print(
                f"\nІтерація k = {k + 1}: матриця D({k + 1}) збігається з D({k}) (змін немає)."
            )

    return D


def main() -> None:

    adj = build_adjacency_list(N, EDGES)
    pred, dist = dijkstra(adj, START_VERTEX)
    print_dijkstra_table(N, START_VERTEX, pred, dist)


    W = build_weight_matrix(N, EDGES)
    D = floyd(W)


    dijkstra_row = [dist[v] for v in range(1, N + 1)]
    floyd_row = D[START_VERTEX - 1]

    print("\n=== ЗВІРКА РЕЗУЛЬТАТІВ ===")
    print(f"Алгоритм Дейкстри (вершина {START_VERTEX}): {dijkstra_row}")
    print(f"Алгоритм Флойда   (рядок {START_VERTEX}):   {floyd_row}")
    print("Результати повністю збігаються:", dijkstra_row == floyd_row)


if __name__ == "__main__":
    main()
