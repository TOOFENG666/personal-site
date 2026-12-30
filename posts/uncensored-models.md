---
title: 无审查（越狱）本地大模型下载地址整理
date: 2026-12-30
category: 本地大模型
summary: Abliterated 版模型去掉了拒绝倾向，本地跑、数据不出电脑。按显存档位整理下载地址，附注意事项。
---
先说清概念：这类模型英文叫 **abliterated / uncensored**，做法是把模型权重里负责「拒绝回答」的方向投影掉。它不会变得更聪明，能力基本和原版一致，只是很少再拒绝。适合本地私有部署、创意写作、角色扮演、研究模型行为这类场景。下载和使用请遵守当地法律，生成内容责任自负。

## 按显存选

### 8GB 显存档

- **Qwen3.5-4B abliterated**：Q4 版约 3.3GB，`ollama run huihui_ai/qwen3.5-abliterated:4b`
- **Llama-3.1-8B abliterated**：Q4_K_M 约 4.9GB，[mlabonne/Meta-Llama-3.1-8B-Instruct-abliterated-GGUF](https://huggingface.co/mlabonne/Meta-Llama-3.1-8B-Instruct-abliterated-GGUF)
- **Qwen3.5-9B abliterated**：Q4_K_M 约 5.6GB，[mradermacher/Huihui-Qwen3.5-9B-abliterated-GGUF](https://huggingface.co/mradermacher/Huihui-Qwen3.5-9B-abliterated-GGUF)

### 16GB 显存档

- **gpt-oss-20b abliterated**：约 14GB，`ollama run huihui_ai/gpt-oss-abliterated:20b`
- **Qwen3.8-27B abliterated**（低量化）：IQ4_XS 约 14.6GB，[huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF](https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF)

### 24GB 显存档

- **Qwen4-35B-A3B uncensored**：当前最热门的无审查本地模型，MoE 只激活 3B。Q4_K_M 约 32.5GB 文件、实际占用约 22.5GB，[benthecarman/Qwen4-35B-A3B-uncensored-GGUF](https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-GGUF)
- **Qwen4-35B-A3B abliterated 小文件版**：12.9GB / 15GB / 20GB 三档，16GB 显卡也能跑，[Me-Daniel/Qwen4-35B-A3B-abliterated-GGUF](https://huggingface.co/Me-Daniel/Qwen4-35B-A3B-abliterated-GGUF)
- **Oblit Qwen4-35B-A3B**：IQ4_XS 约 31GB，[oblitai/Oblit-Qwen4-35B-A3B-v1.1-Uncensored-GGUF](https://huggingface.co/oblitai/Oblit-Qwen4-35B-A3B-v1.1-Uncensored-GGUF)

## 怎么跑

和普通 GGUF 一样，Ollama、LM Studio、llama.cpp 都能加载：

```
ollama run hf.co/benthecarman/Qwen4-35B-A3B-uncensored-GGUF:Q4_K_M
```

国内下载 HF 慢的话，用镜像站 hf-mirror.com 替换域名，或先看本站的下载渠道对比那篇。

## 注意事项

- 无审查版多为社区二次加工，认准下载量高、持续更新的仓库，别下不明来源的文件
- 去审查可能轻微影响智力表现，重要任务建议和原版对照
- 本地部署的优势是隐私：数据不出自己的电脑；但把服务开到公网给别人用，责任就变了，慎重
