"""LLM Inference Engines Directory — curated registry.

A catalog of tools for running large language models: high-throughput serving
engines, desktop/local apps, libraries/runtimes, embedded runtimes, and routers.
Entries are public projects/products catalogued with links — no third-party code
is vendored here.

Each entry records: name, organization, category, primary language, whether it
exposes an OpenAI-compatible API, GPU/CPU support, whether it is self-hostable,
license, a short note about quantization/format support, and a link. Specs
reflect public docs at time of writing — verify against the source. Curation is
best-effort and community-correctable via PRs; uncertain fields are omitted.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum


class Category(Enum):
    serving = "serving"
    local_app = "local_app"
    library = "library"
    embedded = "embedded"
    router = "router"

    @property
    def label(self) -> str:
        return {
            "serving": "High-Throughput Serving Engines",
            "local_app": "Desktop / Local Apps",
            "library": "Libraries / Runtimes",
            "embedded": "Embedded / Single-File",
            "router": "Gateways / Routers",
        }[self.value]


@dataclass(frozen=True)
class Engine:
    name: str
    org: str
    category: Category
    language: str
    license: str
    openai_compatible: bool = False
    gpu: bool = False
    cpu: bool = False
    self_host: bool = True
    quant: str = ""           # short note on quantization/formats supported
    repo: str = ""
    homepage: str = ""
    tags: tuple[str, ...] = field(default_factory=tuple)


# ---------------------------------------------------------------------------
# Registry — curated, public inference engines / runtimes (links only).
# ---------------------------------------------------------------------------
ENGINES: list[Engine] = [
    # --- High-throughput serving ---
    Engine("vLLM", "vLLM project (PyTorch Fdn.)", Category.serving, "Python/CUDA", "Apache-2.0",
           openai_compatible=True, gpu=True, quant="AWQ, GPTQ, FP8, INT4/8",
           repo="https://github.com/vllm-project/vllm",
           tags=("paged-attention", "throughput")),
    Engine("TGI", "Hugging Face", Category.serving, "Rust/Python", "Apache-2.0",
           openai_compatible=True, gpu=True, quant="AWQ, GPTQ, EETQ, FP8",
           repo="https://github.com/huggingface/text-generation-inference",
           tags=("production", "rust")),
    Engine("SGLang", "SGLang team", Category.serving, "Python/CUDA", "Apache-2.0",
           openai_compatible=True, gpu=True, quant="FP8, AWQ, GPTQ",
           repo="https://github.com/sgl-project/sglang",
           tags=("radixattention", "structured-output")),
    Engine("TensorRT-LLM", "NVIDIA", Category.serving, "C++/Python", "Apache-2.0",
           openai_compatible=True, gpu=True, quant="FP8, INT4 AWQ, SmoothQuant",
           repo="https://github.com/NVIDIA/TensorRT-LLM",
           tags=("nvidia", "max-perf")),
    Engine("LMDeploy", "InternLM / OpenMMLab", Category.serving, "Python/C++", "Apache-2.0",
           openai_compatible=True, gpu=True, quant="W4A16, KV INT8",
           repo="https://github.com/InternLM/lmdeploy",
           tags=("turbomind",)),
    Engine("Aphrodite Engine", "PygmalionAI", Category.serving, "Python/CUDA", "AGPL-3.0",
           openai_compatible=True, gpu=True, quant="many (GPTQ, AWQ, FP8, GGUF, ...)",
           repo="https://github.com/PygmalionAI/aphrodite-engine",
           tags=("vllm-fork", "many-quant")),
    Engine("OpenLLM", "BentoML", Category.serving, "Python", "Apache-2.0",
           openai_compatible=True, gpu=True, quant="via backends (vLLM, etc.)",
           repo="https://github.com/bentoml/OpenLLM",
           tags=("deploy", "bentoml")),
    Engine("Friendli / PEFT-serving", "FriendliAI", Category.serving, "—", "proprietary",
           openai_compatible=True, gpu=True, self_host=False, quant="FP8, INT8",
           homepage="https://friendli.ai", tags=("managed", "fast")),
    Engine("Triton Inference Server", "NVIDIA", Category.serving, "C++/Python", "BSD-3-Clause",
           gpu=True, cpu=True, quant="backend-dependent",
           repo="https://github.com/triton-inference-server/server",
           tags=("multi-framework", "enterprise")),
    Engine("Ray Serve", "Anyscale (Ray)", Category.serving, "Python", "Apache-2.0",
           openai_compatible=True, gpu=True, cpu=True, quant="backend-dependent",
           repo="https://github.com/ray-project/ray",
           tags=("scaling", "orchestration")),
    Engine("ktransformers", "KVCache.AI / Tsinghua", Category.serving, "Python/C++", "Apache-2.0",
           openai_compatible=True, gpu=True, cpu=True, quant="GGUF, expert-offload",
           repo="https://github.com/kvcache-ai/ktransformers",
           tags=("moe", "cpu-gpu-offload")),

    # --- Desktop / local apps ---
    Engine("Ollama", "Ollama", Category.local_app, "Go", "MIT",
           openai_compatible=True, gpu=True, cpu=True, quant="GGUF (Q2–Q8)",
           repo="https://github.com/ollama/ollama", homepage="https://ollama.com",
           tags=("easy", "modelfile")),
    Engine("LM Studio", "LM Studio", Category.local_app, "—", "proprietary (free)",
           openai_compatible=True, gpu=True, cpu=True, quant="GGUF, MLX",
           homepage="https://lmstudio.ai", tags=("gui", "desktop")),
    Engine("Jan", "Jan / Menlo", Category.local_app, "TypeScript", "AGPL-3.0",
           openai_compatible=True, gpu=True, cpu=True, quant="GGUF",
           repo="https://github.com/janhq/jan", homepage="https://jan.ai",
           tags=("offline", "open-source")),
    Engine("GPT4All", "Nomic AI", Category.local_app, "C++/Python", "MIT",
           gpu=True, cpu=True, quant="GGUF",
           repo="https://github.com/nomic-ai/gpt4all", homepage="https://gpt4all.io",
           tags=("desktop", "local-docs")),
    Engine("KoboldCpp", "community", Category.local_app, "C/C++", "AGPL-3.0",
           openai_compatible=True, gpu=True, cpu=True, quant="GGUF",
           repo="https://github.com/LostRuins/koboldcpp",
           tags=("single-binary", "storywriting")),
    Engine("text-generation-webui", "oobabooga", Category.local_app, "Python", "AGPL-3.0",
           openai_compatible=True, gpu=True, cpu=True, quant="GGUF, GPTQ, AWQ, EXL2",
           repo="https://github.com/oobabooga/text-generation-webui",
           tags=("gradio", "multi-backend")),
    Engine("Msty", "Msty", Category.local_app, "—", "proprietary (free)",
           openai_compatible=True, gpu=True, cpu=True, quant="GGUF",
           homepage="https://msty.app", tags=("gui", "rag")),

    # --- Libraries / runtimes ---
    Engine("llama.cpp", "ggml-org (Georgi Gerganov)", Category.library, "C/C++", "MIT",
           openai_compatible=True, gpu=True, cpu=True, quant="GGUF (1.5–8 bit), K-quants, IQ",
           repo="https://github.com/ggml-org/llama.cpp",
           tags=("ggml", "cpu", "foundational")),
    Engine("MLC LLM", "MLC team", Category.library, "Python/TVM", "Apache-2.0",
           openai_compatible=True, gpu=True, cpu=True, quant="group quant (q4f16, ...)",
           repo="https://github.com/mlc-ai/mlc-llm",
           tags=("tvm", "cross-platform", "webgpu")),
    Engine("ExLlamaV2", "turboderp", Category.library, "Python/C++", "MIT",
           gpu=True, quant="EXL2 (2–8 bit), GPTQ",
           repo="https://github.com/turboderp/exllamav2",
           tags=("fast", "consumer-gpu")),
    Engine("CTransformers / ctransformers", "community", Category.library, "Python/C", "MIT",
           cpu=True, gpu=True, quant="GGUF/GGML",
           repo="https://github.com/marella/ctransformers",
           tags=("python-bindings",)),
    Engine("MLX-LM", "Apple", Category.library, "Python", "MIT",
           gpu=True, quant="4/8-bit (MLX)",
           repo="https://github.com/ml-explore/mlx-examples",
           tags=("apple-silicon", "metal")),
    Engine("CTranslate2", "OpenNMT / SYSTRAN", Category.library, "C++/Python", "MIT",
           cpu=True, gpu=True, quant="INT8, INT16, FP16",
           repo="https://github.com/OpenNMT/CTranslate2",
           tags=("fast-inference", "transformers")),
    Engine("PowerInfer", "SJTU-IPADS", Category.library, "C++", "MIT",
           gpu=True, cpu=True, quant="GGUF + sparsity",
           repo="https://github.com/SJTU-IPADS/PowerInfer",
           tags=("sparse-activation", "consumer-gpu")),

    # --- Embedded / single-file ---
    Engine("llamafile", "Mozilla Ocho", Category.embedded, "C/C++", "Apache-2.0 + others",
           openai_compatible=True, gpu=True, cpu=True, quant="GGUF",
           repo="https://github.com/Mozilla-Ocho/llamafile",
           tags=("single-file", "cosmopolitan", "portable")),
    Engine("transformers.js", "Hugging Face", Category.embedded, "JavaScript", "Apache-2.0",
           cpu=True, gpu=True, quant="ONNX (q4/q8)",
           repo="https://github.com/huggingface/transformers.js",
           tags=("browser", "webgpu", "onnx")),
    Engine("WebLLM", "MLC team", Category.embedded, "TypeScript", "Apache-2.0",
           openai_compatible=True, gpu=True, quant="group quant",
           repo="https://github.com/mlc-ai/web-llm",
           tags=("browser", "webgpu")),
    Engine("llama-cpp-python", "community (abetlen)", Category.embedded, "Python/C++", "MIT",
           openai_compatible=True, gpu=True, cpu=True, quant="GGUF",
           repo="https://github.com/abetlen/llama-cpp-python",
           tags=("bindings", "server")),

    # --- Gateways / routers ---
    Engine("LiteLLM", "BerriAI", Category.router, "Python", "MIT",
           openai_compatible=True, self_host=True, quant="n/a (proxy)",
           repo="https://github.com/BerriAI/litellm",
           tags=("100+ providers", "proxy", "openai-format")),
    Engine("LocalAI", "Ettore Di Giacinto", Category.router, "Go", "MIT",
           openai_compatible=True, gpu=True, cpu=True, quant="GGUF + backends",
           repo="https://github.com/mudler/LocalAI",
           tags=("drop-in-openai", "multi-backend")),
    Engine("OpenRouter", "OpenRouter", Category.router, "—", "proprietary",
           openai_compatible=True, self_host=False, quant="n/a (aggregator)",
           homepage="https://openrouter.ai",
           tags=("aggregator", "many-models")),
    Engine("Portkey Gateway", "Portkey", Category.router, "TypeScript", "MIT",
           openai_compatible=True, self_host=True, quant="n/a (gateway)",
           repo="https://github.com/Portkey-AI/gateway",
           tags=("gateway", "observability")),
]
