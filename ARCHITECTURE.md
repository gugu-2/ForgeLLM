# ForgeLLM Architecture Overview

**ForgeLLM** organizes **ForgeLM** into progressive, self-contained modules and a reusable Python package:

| Layer / Stage | Directory | Package Module | Purpose |
|---|---|---|---|
| Data & Tokenization | `ch02/` | `llms_from_scratch.ch02` | Sliding-window datasets, BPE tokenization, DataLoader |
| Attention | `ch03/` | `llms_from_scratch.ch03` | Self-attention, causal attention, multi-head attention |
| Model Core | `ch04/` | `llms_from_scratch.ch04` | LayerNorm, GELU, FeedForward, TransformerBlock, GPTModel |
| Pretraining | `ch05/` | `llms_from_scratch.ch05` | Training loop, loss evaluation, weight loading, generation |
| Classification | `ch06/` | `llms_from_scratch.ch06` | Sequence classification finetuning and evaluation |
| Instruction Tuning | `ch07/` | `llms_from_scratch.ch07` | Instruction dataset collation, DPO, and model evaluation |
| KV Cache & Variants | `ch04/03_kv-cache`–`10_kv-sharing` | `llms_from_scratch.kv_cache` | KV caching, GQA, MLA, SWA, MoE, DeltaNet, DSA |
| Appendices | `appendix-A/`–`appendix-E/` | `llms_from_scratch.appendix_*` | PyTorch basics, DDP, training utilities, LoRA |
