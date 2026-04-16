# BGE Embedding API 使用说明

本服务基于 FastAPI，使用本地目录中的 **bge-small-zh-v1.5** 模型提供 `/embeddings` 接口。模型路径在代码里写为 **`../bge-small-zh-v1.5`**（相对 **bge-api** 目录），因此请保持仓库结构为：

```text
<项目根目录>/
  bge-api/           ← 在此目录下执行 python3 start.py
    start.py
    requirements.txt
  bge-small-zh-v1.5/
    ...
```

---

## 1. 创建虚拟环境

在终端中进入 **项目根目录**（包含 `bge-api` 与 `bge-small-zh-v1.5` 的那一层），例如：

```bash
cd /path/to/rag
```

使用 Python 3 创建虚拟环境（示例目录名 `rag_venv`，可自定）：

```bash
python3 -m venv rag_venv
```

---

## 2. 激活虚拟环境

**macOS / Linux：**

```bash
source rag_venv/bin/activate
```

激活成功后，命令行前一般会显示 `(rag_venv)`。

---

## 3. 安装依赖

仍在项目根目录下执行：

```bash
pip install -r bge-api/requirements.txt
```

首次安装会下载 PyTorch、transformers 等，耗时可能较长。

---

## 4. 启动服务

**必须**在 **`bge-api` 目录**下启动，否则找不到 `../bge-small-zh-v1.5`：

```bash
cd bge-api
python3 start.py
```

看到终端出现 uvicorn 监听日志，且输出 `Embedding 模型加载完成`，即表示服务已就绪。

- 默认地址：**http://127.0.0.1:8000**
- 交互式接口文档：**http://127.0.0.1:8000/docs**

停止服务：在运行该进程的终端中按 **Ctrl+C**。

---

## 5. 简单自测

在 **`bge-api` 已启动**的前提下，另开一个终端：

```bash
curl -s -X POST "http://127.0.0.1:8000/embeddings" \
  -H "Content-Type: application/json" \
  -d '{"texts":["测试句子"]}'
```

若返回 JSON 中包含 `embeddings` 数组，即接口正常。

---

## 7. 常见问题

**启动后进程马上退出**

- 请确认是在 **`bge-api` 目录**下执行 `python3 start.py`（见上文目录结构）。
- 请确认 **`bge-small-zh-v1.5`** 与 **`bge-api`** 同级，且模型文件完整。

**macOS 上出现 urllib3 / LibreSSL 相关警告**

- 多为系统 Python 与 LibreSSL 组合导致，一般不影响本机推理与本地 HTTP 访问；若需消除警告，可使用 Homebrew 等方式安装链接 OpenSSL 的 Python 并重建虚拟环境。

**Python 版本**

- 建议使用 **Python 3.9+**（代码中使用了 `list[str]` 等写法）。
