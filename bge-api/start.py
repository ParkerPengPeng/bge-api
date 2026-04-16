import warnings

# macOS 自带 Python 常链接 LibreSSL；urllib3 v2 会提示但仍可用于常规 HTTP
try:
    from urllib3.exceptions import NotOpenSSLWarning

    warnings.filterwarnings("ignore", category=NotOpenSSLWarning)
except ImportError:
    pass

from fastapi import FastAPI
from pydantic import BaseModel
from sentence_transformers import SentenceTransformer
import numpy as np
import os


app = FastAPI()

# 加载本地模型（只加载一次）
MODEL_PATH = os.path.abspath("../bge-small-zh-v1.5")
model = SentenceTransformer(MODEL_PATH)

print("Embedding 模型加载完成")

class EmbeddingRequest(BaseModel):
    texts: list[str]

@app.post("/embeddings")
def get_embeddings(request: EmbeddingRequest):
    embeddings = model.encode(
        request.texts,
        normalize_embeddings=True
    )

    return {
        "embeddings": embeddings.tolist()
    }


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)