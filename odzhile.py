import networkx as nx
import matplotlib.pyplot as plt
from math import gcd


def compute_layers(n):
    modulus = 2 ** n
    S1 = {(2 ** (n - 1), 2 ** (n - 1))}
    S2 = {(2 ** (n - 1), 0), (0, 2 ** (n - 1))}

    half = 2 ** (n - 2)
    base = 2 ** (n - 1)
    S3 = {
        (base - half, base - half),
        (base - half, base + half),
        (base + half, base - half),
        (base + half, base + half)
    }

    layers = [S1, S2, S3]
    j = 4

    while True:
        X = set()
        S_j = set()

        for x, y in layers[j - 2]:
            if x != 0 and y != 0:
                if x == y:
                    S_j.add((x, 0))
                    S_j.add((0, x))
                else:
                    X.add(x)

        X = sorted(X)

        if len(X) < 2:
            break

        if len(X) % 2 == 1:
            midpoints = [(X[p] + X[p + 1]) // 2 for p in range(len(X) - 1)]
            first_extra = 2 * X[0] - midpoints[0]
            last_extra = 2 * X[-1] - midpoints[-1]
            all_values = midpoints + [first_extra, last_extra]

            for s in all_values:
                for t in all_values:
                    if 0 <= s < modulus and 0 <= t < modulus:
                        S_j.add((s, t))
        else:
            A = [(X[p] + X[p + 1]) // 2 for p in range(len(X) - 1)]
            B = X

            for s in A:
                for t in B:
                    if 0 <= s < modulus and 0 <= t < modulus:
                        S_j.add((s, t))
                        S_j.add((t, s))
        layers.append(S_j)

        if len(X) >= 2:
            avg = (X[0] + X[1]) // 2
            if gcd(2, avg) == 1:
                break

        j += 1
        if j > 2 * n:
            break
    return layers[:2 * n - 1]


def build_graph_from_layers(layers, n):
    G = nx.Graph()
    k = len(layers)
    half = (2 * n - 1 + 1) // 2
    for j, layer in enumerate(layers, start=1):
        for vertex in layer:
            G.add_node(vertex)

    for j in range(1, k + 1):
        if j <= half:
            layer_j = list(layers[j - 1])
            for i1, v1 in enumerate(layer_j):
                for v2 in layer_j[i1:]:
                    if v1 == v2:
                        G.add_edge(v1, v2)
                    else:
                        G.add_edge(v1, v2)

    for j in range(1, half + 1):
        max_r = 2 * n - j
        for r in range(j + 1, max_r + 1):
            if r <= k:
                for v1 in layers[j - 1]:
                    for v2 in layers[r - 1]:
                        if v1 != v2:
                            G.add_edge(v1, v2)

    return G


def zero_divisor_graph_via_algorithm(n):
    layers = compute_layers(n)
    G = build_graph_from_layers(layers, n)
    return G, layers


def print_layers_info(layers, n):
    print(f"\n=== Слои для n={n} ===")
    print(f"Всего слоев: {len(layers)} (должно быть 2n-1 = {2 * n - 1})")

    for j, layer in enumerate(layers, start=1):
        expected_size = 2 ** (j - 1)
        print(f"\nS_{j}: {len(layer)} элементов (ожидалось {expected_size})")

        sample = list(layer)[:5]
        for v in sample:
            print(f"  {v[0]}+{v[1]}i")
        if len(layer) > 5:
            print(f"  ... и еще {len(layer) - 5} элементов")


def draw_graph(G, n):
    pos = nx.spring_layout(G, seed=42)
    plt.figure(figsize=(12, 10))

    nx.draw_networkx_nodes(G, pos, node_size=500, node_color='lightblue', edgecolors='black')

    regular_edges = [(u, v) for u, v in G.edges() if u != v]
    loops = [v for v in G.nodes() if G.has_edge(v, v)]

    nx.draw_networkx_edges(G, pos, edgelist=regular_edges, width=1.5, edge_color='gray')

    for v in loops:
        x, y = pos[v]
        circle = plt.Circle((x, y + 0.1), 0.08, color='red', fill=False, linewidth=1.5)
        plt.gca().add_patch(circle)

    labels = {}
    for v in G.nodes():
        a, b = v
        if b == 0:
            labels[v] = f"{a}"
        elif a == 0:
            labels[v] = f"{b}i"
        else:
            labels[v] = f"{a}+{b}i"

    nx.draw_networkx_labels(G, pos, labels, font_size=8)

    plt.title(f"Граф делителей нуля для Z_{2^n}[i] (n={n})\n"
              f"Вершин: {G.number_of_nodes()}, Ребер: {G.number_of_edges()}")
    plt.axis('off')
    plt.tight_layout()
    plt.show()



print("\n1. Построение для n = 2...")
n = 2
G2, layers2 = zero_divisor_graph_via_algorithm(n)
print_layers_info(layers2, n)
print(f"\nГраф: {G2.number_of_nodes()} вершин, {G2.number_of_edges()} ребер (включая петли)")
draw_graph(G2, n)

print("\n" + "=" * 60)
print("2. Построение для n = 3...")
n = 3
G3, layers3 = zero_divisor_graph_via_algorithm(n)
print_layers_info(layers3, n)
print(f"\nГраф: {G3.number_of_nodes()} вершин, {G3.number_of_edges()} ребер (включая петли)")
draw_graph(G3, n)

print("\n" + "=" * 60)
print("3. Проверка для n = 4...")
n = 4
G4, layers4 = zero_divisor_graph_via_algorithm(n)
print_layers_info(layers4, n)
print(f"\nГраф: {G4.number_of_nodes()} вершин, {G4.number_of_edges()} ребер (включая петли)")
draw_graph(G4, n)
