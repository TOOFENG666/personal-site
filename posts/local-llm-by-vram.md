---
title: 按显存选本地大模型：8GB 到 24GB 下载清单
date: 2026-12-30
category: 本地大模型
summary: 显卡几 GB 就下哪个模型，附 Hugging Face、魔搭和 Ollama 下载方式，照着抄就行。
---
本地跑大模型，先看显存再选模型。4-bit 量化（Q4_K_M）大致每 1B 参数占 0.6GB，再给上下文和系统留 2GB 余量。下面按档位给下载地址。

## 8GB 显存

- **Qwen3-8B**：中文强、速度快。GGUF 版 [Qwen/Qwen3-8B-GGUF](https://huggingface.co/Qwen/Qwen3-8B-GGUF)，或 `ollama run qwen3:8b`
- **Qwen3-4B**：更轻，Q4 版约 2.5GB，笔记本也能跑。`ollama run qwen3:4b`

## 12–16GB 显存

- **Gemma 4 12B**：多模态，能看图，Q4_K_M 约 7GB。GGUF 版 [liodon-ai/gemma-4-12B-it-GGUF](https://huggingface.co/liodon-ai/gemma-4-12B-it-GGUF)，或 `ollama run gemma4:12b`
- **DeepSeek-R1-Distill-Qwen-14B**：推理强，Q4 版约 9GB。魔搭搜 `DeepSeek-R1-Distill-Qwen-14B-GGUF`，或 `ollama run deepseek-r1:14b`
- **gpt-oss-20b**：MoE 架构，16GB 机器上的推理好手。`ollama run gpt-oss:20b`

## 24GB 显存

- **Qwen3.8-27B**：当前 24GB 档最强全能选手，Q4_K_M 约 17GB。GGUF 版 [SoAIHQ/Qwen3.8-27B-GGUF](https://huggingface.co/SoAIHQ/Qwen3.8-27B-GGUF)
- **Qwen4-35B-A3B**：MoE 只激活 3B，速度快、上下文长，下载见本站另一篇
- **Qwen3-Coder-30B-A3B**：写代码专用，激活参数小、生成快。`ollama run qwen3-coder:30b`

## 下载渠道怎么选

- **魔搭 ModelScope**（modelscope.cn）：国内速度最快，国产模型最全
- **Hugging Face**（huggingface.co）：全球最全，国内直连慢，可用镜像站 hf-mirror.com
- **Ollama**（ollama.com）：一条命令下载加运行，新手最省事
- **LM Studio**：图形界面，应用内搜模型名直接下

量化档位新手直接选 Q4_K_M，显存有余再上 Q5_K_M 或 Q6_K；Q2、Q3 只在显存实在不够时用，质量掉得明显。
