from fastapi import FastAPI, Header
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Dict, Any, Optional

app = FastAPI(title="Algorithm Visualizer API")

# Configure CORS for local development & production deployments
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

from app.registry.algorithms import ALGORITHMS
from app.tracer.engine import Tracer

class TraceRequest(BaseModel):
    algorithm_id: str
    input_data: Any

@app.get("/api/algorithms")
def get_algorithms():
    def get_desc(a):
        d = a.get("algorithm_desc")
        if isinstance(d, list) and len(d) > 0:
            return d
        sd = a.get("description")
        if isinstance(sd, str) and sd.strip():
            return [sd.strip()]
        if isinstance(sd, list) and len(sd) > 0:
            return sd
        return ["Executes systematic algorithm steps."]

    # Return all fields except line_map and code (keep payload small for listing)
    return [
        {
            "id": a["id"],
            "name": a["name"],
            "category": a["category"],
            "time_complexity": a.get("time_complexity") or a.get("timeComplexity", "O(N)"),
            "space_complexity": a.get("space_complexity") or a.get("spaceComplexity", "O(1)"),
            "algorithm_desc": get_desc(a)
        }
        for a in ALGORITHMS
    ]

@app.post("/api/trace")
def trace_algorithm(req: TraceRequest):
    algo_def = next((a for a in ALGORITHMS if a["id"] == req.algorithm_id), None)
    if not algo_def:
        return {"error": "Algorithm not found"}

    code_str = algo_def.get("code") or algo_def.get("python_code", "")
    input_data = req.input_data

    # Auto-wrap input_data if algorithm expects a dict with 'arr' but received a raw list
    if isinstance(input_data, list) and ("params.get(" in code_str or "params.get(" in code_str.replace(" ", "")):
        input_data = {"arr": input_data}

    tracer = Tracer(code_str, input_data)
    try:
        steps = tracer.run()
    except Exception as e:
        return {"error": f"Execution error with custom input: {str(e)}", "steps": []}
            
    return {
        "algorithm_id": req.algorithm_id,
        "code": code_str,
        "cpp_code": algo_def.get("cpp_code", ""),
        "pseudocode": algo_def.get("pseudocode", ""),
        "line_map": algo_def.get("line_map", {}),
        "steps": steps
    }

import random
import math

@app.get("/api/complexity/{algorithm_id}")
def get_complexity(algorithm_id: str):
    algo_def = next((a for a in ALGORITHMS if a["id"] == algorithm_id), None)
    if not algo_def:
        return {"error": "Algorithm not found"}

    code_str = algo_def.get("code") or algo_def.get("python_code", "")
    sizes = [10, 20, 50, 100]
    
    cat = algo_def.get("category", "")
    if cat == "Backtracking":
        sizes = [4, 5, 6, 8]
        
    data = []
    
    for size in sizes:
        # Generate worst-case or random case based on algo to ensure clear curve
        if cat == "Backtracking":
            if algorithm_id == "n-queens":
                arr = {"board": [[0]*size for _ in range(size)], "n": size}
            else:
                arr = {"grid": [[0]*9 for _ in range(9)]}
        elif cat in ["Dynamic Programming", "Divide & Conquer", "Flow Networks"]:
            if algorithm_id == "lcs":
                arr = {"s1": "".join(random.choices("ABCDEFGHIJKLMNOPQRSTUVWXYZ", k=size)), "s2": "".join(random.choices("ABCDEFGHIJKLMNOPQRSTUVWXYZ", k=size))}
            elif algorithm_id == "floyd-warshall" or algorithm_id == "ford-fulkerson":
                graph = {str(i): {} for i in range(size)}
                for i in range(size):
                    for j in range(size):
                        if i != j and random.random() > 0.5:
                            graph[str(i)][str(j)] = random.randint(1, 20)
                arr = {"graph": graph, "start": "0", "target": str(size-1)}
            elif algorithm_id == "matrix-chain":
                arr = {"dims": [10 * i for i in range(1, size + 2)]}
            elif algorithm_id == "tsp-dp":
                arr = {"dist_matrix": [[random.randint(10, 50) if i != j else 0 for j in range(size)] for i in range(size)]}
            elif algorithm_id == "karatsuba":
                arr = {"x": 10**size + 1234, "y": 10**size + 5678}
            elif algorithm_id == "strassen":
                arr = {"A": [[random.randint(1, 10) for _ in range(size)] for _ in range(size)], "B": [[random.randint(1, 10) for _ in range(size)] for _ in range(size)]}
            elif algorithm_id == "quickhull":
                arr = {"pts": [[random.randint(0, 100), random.randint(0, 100)] for _ in range(size)]}
            else:
                arr = {"W": size * 10, "wt": [random.randint(1, 20) for _ in range(size)], "val": [random.randint(10, 100) for _ in range(size)]}
        elif cat in ["Greedy Algorithms", "Greedy"]:
            if algorithm_id == "huffman":
                arr = {"chars": [str(i) for i in range(size)], "freqs": [random.randint(1, 100) for _ in range(size)]}
            elif algorithm_id == "fractional-knapsack":
                arr = {"W": size * 10, "wt": [random.randint(1, 20) for _ in range(size)], "val": [random.randint(10, 100) for _ in range(size)]}
            elif algorithm_id == "kruskal":
                nodes = [str(i) for i in range(size)]
                edges = [{"u": str(i), "v": str(i+1), "w": random.randint(1, 20)} for i in range(size-1)]
                arr = {"nodes": nodes, "edges": edges}
            else:
                graph = {str(i): {} for i in range(size)}
                for i in range(size-1):
                    w = random.randint(1, 20)
                    graph[str(i)][str(i+1)] = w
                    graph[str(i+1)][str(i)] = w
                arr = {"graph": graph, "start": "0"}
        else:
            if algorithm_id == "bubble-sort":
                arr = list(range(size, 0, -1))
            else:
                arr = [random.randint(1, 1000) for _ in range(size)]
            
        try:
            tracer = Tracer(code_str, arr, record_steps=False)
            tracer.run()
            empirical = tracer.comparisons + tracer.swaps
        except Exception:
            empirical = size * size
        data.append({"size": size, "empirical": empirical})
        
    # Generate theoretical normalized curve
    max_size = data[-1]["size"]
    max_emp = data[-1]["empirical"]
    
    tc = algo_def.get("time_complexity") or algo_def.get("timeComplexity", "O(n)")
    if isinstance(tc, dict):
        avg_comp = str(tc.get("avg", "O(n)")).lower()
    else:
        avg_comp = str(tc).lower()

    if any(k in avg_comp for k in ["2^", "n!", "m^", "v!"]):
        c = max_emp / (2 ** max_size) if max_size > 0 else 1
        for d in data:
            d["theoretical"] = int(c * (2 ** d["size"]))
    elif any(k in avg_comp for k in ["n^3", "v^3", "n³", "v³"]):
        c = max_emp / (max_size ** 3) if max_size > 0 else 1
        for d in data:
            d["theoretical"] = int(c * (d["size"] ** 3))
    elif any(k in avg_comp for k in ["n^2", "v^2", "n²", "v²", "n*m", "m*n"]):
        c = max_emp / (max_size ** 2) if max_size > 0 else 1
        for d in data:
            d["theoretical"] = int(c * (d["size"] ** 2))
    elif "log" in avg_comp:
        if "n" in avg_comp or "v" in avg_comp or "e" in avg_comp:
            c = max_emp / (max_size * math.log2(max_size)) if max_size > 1 else 1
            for d in data:
                sz = d["size"]
                d["theoretical"] = int(c * (sz * math.log2(max(2, sz))))
        else:
            c = max_emp / math.log2(max_size) if max_size > 1 else 1
            for d in data:
                d["theoretical"] = int(c * math.log2(max(2, d["size"])))
    else:
        c = max_emp / max_size if max_size > 0 else 1
        for d in data:
            d["theoretical"] = int(c * d["size"])
            
    return {"data": data}

class ChatRequest(BaseModel):
    algorithm_id: str
    message: str
    api_key: Optional[str] = None

class VerifyKeyRequest(BaseModel):
    api_key: str

@app.get("/api/tutor/status")
def tutor_status():
    from app.ai.gemini_client import get_api_key
    has_env_key = get_api_key() is not None
    return {"has_env_key": has_env_key}

@app.post("/api/tutor/verify")
def verify_tutor_key(req: VerifyKeyRequest):
    from app.ai.gemini_client import GeminiClient
    client = GeminiClient()
    valid, message = client.verify_key(req.api_key)
    return {"valid": valid, "message": message}

@app.post("/api/tutor/chat")
def tutor_chat(req: ChatRequest, x_gemini_api_key: Optional[str] = Header(None, alias="X-Gemini-API-Key")):
    algo_def = next((a for a in ALGORITHMS if a["id"] == req.algorithm_id), None)
    if not algo_def:
        return {"error": "Algorithm not found"}
    
    key = req.api_key or x_gemini_api_key
    from app.ai.gemini_client import GeminiClient
    client = GeminiClient()
    code_str = algo_def.get("code") or algo_def.get("python_code") or ""
    response_text = client.chat(algo_def["name"], code_str, req.message, api_key=key)
    return {"response": response_text}

@app.get("/api/tutor/notes/{algorithm_id}")
def get_notes(algorithm_id: str, x_gemini_api_key: Optional[str] = Header(None, alias="X-Gemini-API-Key")):
    algo_def = next((a for a in ALGORITHMS if a["id"] == algorithm_id), None)
    if not algo_def:
        return {"error": "Algorithm not found"}
    
    from app.ai.gemini_client import GeminiClient
    client = GeminiClient()
    code_str = algo_def.get("code") or algo_def.get("python_code") or ""
    notes = client.draft_notes(algo_def["name"], code_str, api_key=x_gemini_api_key, algo_def=algo_def)
    return {"notes": notes}


