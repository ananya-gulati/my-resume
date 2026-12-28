"""Resident memory (VmRSS) of one Python process after importing each stack."""
import subprocess, sys, statistics, importlib.metadata as m

CASES = {
    "Bare Python": "pass",
    "FastAPI + uvicorn": "import fastapi, uvicorn; fastapi.FastAPI()",
    "+ Anthropic SDK": "import fastapi, uvicorn, anthropic; fastapi.FastAPI(); anthropic.Anthropic(api_key='x')",
    "+ OpenAI SDK": "import fastapi, uvicorn, openai; fastapi.FastAPI(); openai.OpenAI(api_key='x')",
    "+ LangGraph and LangChain OpenAI": "import fastapi, uvicorn; from langgraph.graph import StateGraph; from langchain_openai import ChatOpenAI; fastapi.FastAPI(); ChatOpenAI(api_key='x', model='m')",
    "+ LangGraph, LangChain OpenAI, Chroma (10k vectors)": "import fastapi, uvicorn, chromadb, numpy as np; from langgraph.graph import StateGraph; from langchain_openai import ChatOpenAI; fastapi.FastAPI(); ChatOpenAI(api_key='x', model='m')\nc=chromadb.EphemeralClient().create_collection('test', embedding_function=None)\nfor b in range(10):\n  c.add(ids=[f'{b}-{i}' for i in range(1000)], embeddings=np.random.rand(1000,1536).astype('float32'))",
}
TAIL = "\nprint([l.split()[1] for l in open('/proc/self/status') if l.startswith('VmRSS')][0])"
for name, code in CASES.items():
    runs = []
    for _ in range(5):
        r = subprocess.run([sys.executable, "-c", code + TAIL], capture_output=True, text=True)
        if r.returncode: print(name, r.stderr[-400:]); break
        runs.append(int(r.stdout.split()[-1]) / 1024)
    if runs: print(f"{name:55s} median {statistics.median(runs):6.0f} MB  range {min(runs):.0f}-{max(runs):.0f}")
print(sys.version.split()[0], {p: m.version(p) for p in ["fastapi","uvicorn","anthropic","openai","langgraph","langchain-openai","chromadb"]})
