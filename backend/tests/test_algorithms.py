import pytest
from app.registry.algorithms import ALGORITHMS
from app.tracer.engine import Tracer

def get_sample_input(algo_id: str, category: str):
    if algo_id == "lcs":
        return {"s1": "ABCDGH", "s2": "AEDFHR"}
    elif algo_id in ["0-1-knapsack", "fractional-knapsack"]:
        return {"W": 8, "wt": [2, 3, 4, 5], "val": [3, 4, 5, 8]}
    elif algo_id == "dijkstra":
        return {
            "graph": {"A": {"B": 4, "C": 2}, "B": {"C": 5, "D": 10}, "C": {"E": 3}, "D": {"F": 11}, "E": {"D": 4}, "F": {}},
            "start": "A"
        }
    elif algo_id == "kruskal":
        return {
            "nodes": ["A", "B", "C", "D"],
            "edges": [
                {"u": "A", "v": "B", "w": 10},
                {"u": "A", "v": "C", "w": 6},
                {"u": "A", "v": "D", "w": 5},
                {"u": "B", "v": "D", "w": 15},
                {"u": "C", "v": "D", "w": 4}
            ]
        }
    elif algo_id == "prim":
        return {
            "graph": {
                "A": {"B": 10, "C": 6, "D": 5},
                "B": {"A": 10, "D": 15},
                "C": {"A": 6, "D": 4},
                "D": {"A": 5, "B": 15, "C": 4}
            },
            "start": "A"
        }
    elif algo_id == "n-queens":
        return {"board": [[0]*4 for _ in range(4)], "n": 4}
    elif algo_id == "sudoku":
        return {"grid": [
            [5,3,4, 6,7,8, 9,1,2],
            [6,7,2, 1,9,5, 3,4,8],
            [1,9,8, 3,4,2, 5,6,7],
            [8,5,9, 7,6,1, 4,2,3],
            [4,2,6, 8,5,3, 7,9,1],
            [7,1,3, 9,2,4, 8,5,6],
            [9,6,1, 5,3,7, 2,8,4],
            [2,8,7, 4,1,9, 6,3,5],
            [3,4,5, 2,8,6, 1,7,0]
        ]}
    elif algo_id == "huffman":
        return {"chars": ["a", "b", "c", "d", "e"], "freqs": [5, 9, 12, 13, 16]}
    elif algo_id == "bellman-ford":
        return {
            "nodes": ["A", "B", "C", "D"],
            "edges": [
                {"u": "A", "v": "B", "w": 4},
                {"u": "A", "v": "C", "w": 2},
                {"u": "B", "v": "C", "w": -1},
                {"u": "C", "v": "D", "w": 2}
            ],
            "start": "A"
        }
    elif algo_id == "floyd-warshall":
        return {
            "graph": {
                "0": {"1": 5, "3": 10},
                "1": {"2": 3},
                "2": {"3": 1},
                "3": {}
            }
        }
    elif algo_id == "coin-change":
        return {"coins": [1, 2, 5], "amount": 11}
    elif algo_id in ["matrix-chain"]:
        return {"dims": [10, 30, 5, 60]}
    elif algo_id in ["tsp-dp", "tsp"]:
        return {"dist_matrix": [[0, 10, 15, 20], [10, 0, 35, 25], [15, 35, 0, 30], [20, 25, 30, 0]]}
    elif algo_id == "karatsuba":
        return {"x": 1234, "y": 5678}
    elif algo_id == "strassen":
        return {"A": [[1, 2], [3, 4]], "B": [[5, 6], [7, 8]]}
    elif algo_id == "quickhull":
        return {"pts": [[0, 3], [1, 1], [2, 2], [4, 4], [0, 0], [1, 2], [3, 1], [3, 3]]}
    elif algo_id in ["ford-fulkerson", "edmonds-karp"]:
        return {
            "graph": {
                "S": {"A": 10, "B": 10},
                "A": {"B": 2, "T": 8},
                "B": {"T": 10},
                "T": {}
            },
            "start": "S",
            "target": "T"
        }
    elif algo_id in ["linear-search", "binary-search"]:
        return {"arr": [1, 3, 5, 7, 9, 11, 13], "target": 7}
    elif algo_id in ["naive-string-matching", "kmp-string-matching", "rabin-karp"]:
        return {"text": "ABABDABACDABABCABAB", "pattern": "ABABCABAB"}
    elif algo_id in ["bfs", "dfs", "topological-sort"]:
        return {
            "graph": {"A": ["B", "C"], "B": ["D"], "C": ["E"], "D": [], "E": []},
            "start": "A"
        }
    elif algo_id == "edit-distance":
        return {"s1": "kitten", "s2": "sitting"}
    elif algo_id == "longest-increasing-subsequence":
        return [10, 22, 9, 33, 21, 50, 41, 60]
    elif algo_id == "activity-selection":
        return {"start": [1, 3, 0, 5, 8, 5], "finish": [2, 4, 6, 7, 9, 9]}
    elif algo_id == "subset-sum":
        return {"arr": [3, 34, 4, 12, 5, 2], "target": 9}
    elif algo_id == "graph-coloring":
        return {"graph": {0: [1, 2], 1: [0, 2], 2: [0, 1]}, "num_colors": 3}
    elif algo_id == "disjoint-set":
        return {"n": 5, "operations": [(0, 1), (1, 2), (3, 4)]}
    elif algo_id == "fenwick-tree":
        return {"arr": [1, 3, 5, 7, 9, 11]}
    elif algo_id == "segment-tree":
        return {"arr": [1, 3, 5, 7, 9, 11]}
    elif algo_id == "trie":
        return {"words": ["hello", "world", "algo", "bench"]}
    elif algo_id in ["graham-scan", "jarvis-march"]:
        return {"pts": [[0, 3], [1, 1], [2, 2], [4, 4], [0, 0], [1, 2], [3, 1], [3, 3]]}
    elif algo_id == "line-intersection":
        return {"p1": [1, 1], "q1": [10, 1], "p2": [1, 2], "q2": [10, 2]}
    elif algo_id == "point-in-polygon":
        return {"polygon": [[0, 0], [10, 0], [10, 10], [0, 10]], "point": [2, 2]}
    elif algo_id == "vertex-cover":
        return {"edges": [("0", "1"), ("1", "2"), ("2", "3")]}
    elif algo_id == "min-max-finding":
        return [3, 5, 1, 9, 2, 8, 4, 7]
    elif algo_id == "median-finding":
        return [12, 3, 5, 7, 4, 19, 26]
    else:
        return [34, 7, 23, 32, 5, 62]

@pytest.mark.parametrize("algo", ALGORITHMS, ids=lambda a: a["id"])
def test_algorithm_execution(algo):
    algo_id = algo["id"]
    code_str = algo.get("code") or algo.get("python_code", "")
    assert len(code_str) > 0, f"Algorithm {algo_id} has empty code"
    
    # Entries that carry their own input and view (the data-structure set)
    # run exactly as the API runs them.
    inp = algo["default_input"] if "default_input" in algo else get_sample_input(algo_id, algo.get("category", ""))
    tracer = Tracer(code_str, inp, view=algo.get("view"), narration=algo.get("narration"))
    steps = tracer.run()
    assert isinstance(steps, list), f"Steps for {algo_id} should be a list"
    assert len(steps) > 0, f"Tracing {algo_id} produced no steps"
