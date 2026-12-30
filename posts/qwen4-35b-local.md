---
title: Qwen4-35B-A3B 本地部署：下载地址与显存对照
date: 2026-12-30
category: 本地大模型
summary: 总参数 35B、每次只激活 3B 的 MoE 模型，16–24GB 显卡就能跑。GGUF 量化版、原始权重、Ollama 三条下载路线整理好了。
---
Qwen4-35B-A3B 是千问 2026 年 12 月开源的 MoE 模型：总参数 35B，但每个 token 只激活 3B，原生多模态、上下文最高 1M，Apache-2.0 协议。这意味着它**跑起来像 3B 模型一样快，脑子却是 35B 的**，是目前本地部署的甜点档。

## 下载地址

- **GGUF 量化版（推荐，llama.cpp / Ollama / LM Studio 直接用）**：[unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- **另一套 GGUF 量化**：[bartowski/Qwen4-35B-A3B-GGUF](https://huggingface.co/bartowski/Qwen4-35B-A3B-GGUF)
- **原始权重（魔搭，国内下载快）**：[Qwen/Qwen4-35B-A3B](https://www.modelscope.cn/models/Qwen/Qwen4-35B-A3B)
- **Ollama 一条命令**：`ollama run qwen4:35b-a3b`（自动下载约 37GB 的 4-bit 版）

## 按显存选量化档位

- **16GB 显卡**：2-bit / 3-bit 量化（如 UD-IQ3_XXS），上下文控制在 32K–64K
- **24GB 显卡（4090 级）**：4-bit 量化 UD-Q4_K_XL 或 Q4_K_M，约 35GB 文件，精度与速度平衡最好
- **32GB 以上内存**：Q5、Q6 量化，接近无损

注意它带一张约 20B 的 n-gram 嵌入表，可以放在 SSD 或内存里按需读取，不必全塞显存，所以实际显存占用比文件体积小。整机内存建议 32GB 起步，硬盘预留 100GB。

## 运行命令示例

```
llama-server -hf abacusai/Qwen4-35B-A3B-GGUF:Q4_K_M --jinja -c 32768
```

需要新版 llama.cpp（支持 Qwen4 架构的版本），旧版本会报不认识架构。启动后浏览器打开本地地址就能聊，也提供 OpenAI 兼容 API。
