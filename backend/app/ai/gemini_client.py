import os
import warnings
from dotenv import load_dotenv

# Suppress legacy google.generativeai deprecation warning when google.genai is available
warnings.filterwarnings("ignore", category=FutureWarning, module="google.generativeai")

# Try importing modern google.genai SDK first
try:
    from google import genai
    HAS_NEW_GENAI = True
except ImportError:
    HAS_NEW_GENAI = False

# Fallback to legacy SDK if installed
try:
    import google.generativeai as legacy_genai
    HAS_LEGACY_GENAI = True
except ImportError:
    HAS_LEGACY_GENAI = False


def get_api_key(custom_key: str = None):
    if custom_key and isinstance(custom_key, str) and custom_key.strip():
        k = custom_key.strip().strip('"').strip("'")
        if k != "your_gemini_api_key_here":
            return k
    load_dotenv(override=True)
    key = os.getenv("GEMINI_API_KEY")
    if key and key.strip() and key.strip() != "your_gemini_api_key_here":
        return key.strip().strip('"').strip("'")
    return None


class GeminiClient:
    MODELS = ["gemini-3.0-flash", "gemini-2.5-flash", "gemini-2.5-flash-lite"]

    def verify_key(self, api_key: str) -> tuple[bool, str]:
        key = get_api_key(api_key)
        if not key:
            return False, "API key is empty or invalid format."
        
        last_err = None

        if HAS_NEW_GENAI:
            try:
                client = genai.Client(api_key=key)
                for m in self.MODELS:
                    try:
                        res = client.models.generate_content(
                            model=m,
                            contents="Reply with 'OK'"
                        )
                        if res and res.text:
                            return True, "API Key successfully validated!"
                    except Exception as ex:
                        last_err = ex
            except Exception as e:
                last_err = e

        if HAS_LEGACY_GENAI:
            try:
                legacy_genai.configure(api_key=key)
                for m in self.MODELS:
                    try:
                        model = legacy_genai.GenerativeModel(m)
                        res = model.generate_content("Reply with 'OK'")
                        if res and res.text:
                            return True, "API Key successfully validated!"
                    except Exception as ex:
                        last_err = ex
            except Exception as e:
                last_err = e

        return False, f"Validation failed: {str(last_err or 'No supported Gemini SDK installed')}"

    def draft_notes(self, algorithm_name: str, code_str: str, api_key: str = None, algo_def: dict = None) -> str:
        key = get_api_key(api_key)
        if not key:
            if algo_def:
                return self._generate_fallback_notes(algo_def)
            return f"""# 📌 {algorithm_name}: Key Ideas

### 💡 Core Intuition
> Learn the fundamental concepts and execution steps for **{algorithm_name}**.

---
> 💡 *Click the **Settings** icon above to configure your Gemini API key for custom AI-powered interactive notes and tutoring!*
"""

        prompt = f"""
You are an expert computer science professor and visual learning specialist.
The student is studying the algorithm: **{algorithm_name}**.
Here is the algorithm code:
```python
{code_str}
```

Write a beautifully formatted, concise, and highly readable "Key Ideas" cheat sheet using Markdown.
Format the response with clean headers, bold key phrases, bullet points, and a table.
Important: Do NOT use LaTeX math delimiters (no $ or $$ or \\times or \\min). Use clean standard text notation like O(m × n), O(min(m, n)), O(N²).

Strictly follow this layout:

# 📌 {algorithm_name}: Key Ideas

### 💡 Core Intuition
> Provide a clear 1-2 sentence high-level explanation or visual analogy of how the algorithm works.

---

### 📊 Complexity Analysis
| Metric | Complexity | Explanation |
| :--- | :--- | :--- |
| **Best Case Time** | `O(...)` | Short explanation |
| **Average Case Time** | `O(...)` | Short explanation |
| **Worst Case Time** | `O(...)` | Short explanation |
| **Space Complexity** | `O(...)` | Auxiliary space explanation |

---

### ⚡ Key Takeaways
- **Algorithmic Paradigm**: (e.g. Sorting, Divide & Conquer, Dynamic Programming, Greedy, Graph Traversal, etc.)
- **Ideal Use Cases**: When should a developer use this algorithm?
- **Key Trade-offs**: Main advantages or drawbacks.

---

### ⚠️ Watch Out (Common Gotchas)
- Highlight 1 or 2 specific bugs, off-by-one errors, loop boundary mistakes, or edge cases to watch out for in code implementation.
"""

        last_error = None

        if HAS_NEW_GENAI:
            try:
                client = genai.Client(api_key=key)
                for m in self.MODELS:
                    try:
                        res = client.models.generate_content(model=m, contents=prompt)
                        if res and res.text:
                            return res.text
                    except Exception as e:
                        last_error = e
            except Exception as e:
                last_error = e

        if HAS_LEGACY_GENAI:
            try:
                legacy_genai.configure(api_key=key)
                for m in self.MODELS:
                    try:
                        model = legacy_genai.GenerativeModel(m)
                        response = model.generate_content(prompt)
                        if response and response.text:
                            return response.text
                    except Exception as e:
                        last_error = e
            except Exception as e:
                last_error = e

        if algo_def:
            return self._generate_fallback_notes(algo_def)
        return f"## Error Generating Response\n\n{str(last_error)}"

    def _generate_fallback_notes(self, algo_def: dict) -> str:
        name = algo_def.get("name", "Algorithm")
        category = algo_def.get("category", "General CS")
        desc = algo_def.get("algorithm_desc")
        if not desc:
            d_val = algo_def.get("description", [])
            desc = [d_val] if isinstance(d_val, str) else d_val
        
        tc = algo_def.get("time_complexity") or algo_def.get("timeComplexity", {})
        if isinstance(tc, str):
            best, avg, worst = tc, tc, tc
        elif isinstance(tc, dict):
            best = tc.get("best", "O(N)")
            avg = tc.get("avg", "O(N)")
            worst = tc.get("worst", "O(N)")
        else:
            best, avg, worst = "O(N)", "O(N)", "O(N)"
            
        sc = algo_def.get("space_complexity") or algo_def.get("spaceComplexity", "O(1)")
        
        first_desc = desc[0] if desc and len(desc) > 0 else f"Executes a systematic sequence of operations to solve {name}."
        steps_md = "\n".join([f"{i+1}. **{step}**" for i, step in enumerate(desc)]) if desc else f"1. **Execute {name}**"
        
        return f"""# 📌 {name}: Key Ideas

### 💡 Core Intuition
> **{name}** is a **{category}** algorithm. {first_desc}

---

### 📊 Complexity Breakdown
| Performance Metric | Complexity | Operational Behavior |
| :--- | :--- | :--- |
| **Best Case Time** | `{best}` | Achieved under optimal initial input arrangements. |
| **Average Case Time** | `{avg}` | Expected runtime across typical input distributions. |
| **Worst Case Time** | `{worst}` | Maximum execution time under adverse input ordering. |
| **Space Complexity** | `{sc}` | Auxiliary memory required during execution. |

---

### ⚡ Execution Steps
{steps_md}

---

### 🎯 Key Takeaways & Trade-offs
- **Algorithmic Family**: `{category}`
- **Primary Advantage**: Deterministic state transitions with transparent line-by-line tracing.
- **Memory Footprint**: Auxiliary space bounded by `{sc}`.

---

### ⚠️ Common Gotchas
- Pay close attention to loop indices and boundary edge cases.
- Verify termination conditions to prevent infinite execution paths.

---
> 💡 *Want interactive Q&A and deeper AI insights? Click the **Settings** icon above to configure your Gemini API Key.*
"""

    def chat(self, algorithm_name: str, code_str: str, message: str, api_key: str = None) -> str:
        key = get_api_key(api_key)
        if not key:
            return "🔑 API Key missing. Please set your Gemini API key in AI Tutor Settings."

        prompt = f"""
You are an expert CS tutor helping a student understand {algorithm_name}.
The student is currently looking at this code:
{code_str}

The student asks: "{message}"

Answer concisely and helpfully. Do not give away complete answers if they are asking a concept question, guide them.
"""
        last_error = None

        if HAS_NEW_GENAI:
            try:
                client = genai.Client(api_key=key)
                for m in self.MODELS:
                    try:
                        res = client.models.generate_content(model=m, contents=prompt)
                        if res and res.text:
                            return res.text
                    except Exception as e:
                        last_error = e
            except Exception as e:
                last_error = e

        if HAS_LEGACY_GENAI:
            try:
                legacy_genai.configure(api_key=key)
                for m in self.MODELS:
                    try:
                        model = legacy_genai.GenerativeModel(m)
                        response = model.generate_content(prompt)
                        if response and response.text:
                            return response.text
                    except Exception as e:
                        last_error = e
            except Exception as e:
                last_error = e

        return f"Error from AI Tutor: {str(last_error)}"

