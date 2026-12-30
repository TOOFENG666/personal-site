---
title: GGUF 模型下载渠道对比：魔搭、HF 镜像、Ollama
date: 2026-12-29
category: 本地大模型
summary: 同一个模型文件，四个下载渠道速度差几倍。国内环境下怎么下最快、命令怎么写，一篇说清。
---
本地大模型基本都用 GGUF 格式，一个文件下完就能跑。渠道选对，下载时间能差好几倍。

## 魔搭 ModelScope（国内首选）

阿里旗下，国内 CDN，Qwen、DeepSeek 等国产模型官方都在这。网页搜模型名点下载，或者命令行：

```
pip install modelscope
modelscope download --model Qwen/Qwen3-8B-GGUF --local_dir ./models
```

## Hugging Face 镜像

HF 是全球最大的模型仓库，但国内直连经常超时。用镜像站 hf-mirror.com 替代：

```
pip install -U huggingface_hub
export HF_ENDPOINT=https://hf-mirror.com
hf download Qwen/Qwen3-8B-GGUF --local-dir ./models
```

Windows 在 PowerShell 里把 export 换成 `$env:HF_ENDPOINT="https://hf-mirror.com"`。

## Ollama（最省事）

装好 Ollama 后一条命令搞定下载和运行，模型存在它自己的目录里：

```
ollama run qwen3:8b
ollama run deepseek-r1:14b
ollama run gemma4:12b
```

缺点是下载走海外线路，国内可能慢；也可以先从魔搭下好 GGUF 文件，再用 Modelfile 导入 Ollama。

## LM Studio（图形界面）

不想碰命令行就用它，应用里搜模型名、选量化档位、点下载，下载完直接聊天，还能一键开本地 API 服务。

## 几个提醒

- 只下 GGUF 量化文件，别把整个原始权重仓库拖下来，体积差好几倍
- 文件名里的 Q4_K_M 是量化档位，新手选它
- 带 mmproj 的文件是看图用的视觉模块，需要图片输入时和主文件一起下
- 下载中断不用怕，上面几个工具都支持断点续传
