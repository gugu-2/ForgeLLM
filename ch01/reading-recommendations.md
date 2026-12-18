# Recommendations for Working Through ForgeLLM

Below are practical study notes for getting the most out of **ForgeLLM** and building **ForgeLM** from scratch.

Each module builds on the previous one, so working through the chapters in order is strongly recommended.

&nbsp;
### 1) First pass (concepts)

Read through a chapter's concepts and architecture diagrams from start to finish without running code yet. The goal of this first pass is to understand the big picture in a focused 20-minute session without getting bogged down in implementation details.

&nbsp;
### 2) Second pass (hands-on with ForgeLM code)

On the second pass, run and experiment with the chapter's **ForgeLM** notebooks and scripts. Retyping or modifying small pieces of code helps reinforce how each tensor shape and layer fits together.

If you observe different results, check your package versions, random seeds, and device backend (CPU, CUDA, or MPS) using the [Troubleshooting Guide](../troubleshooting.md).

&nbsp;
### 3) Exercises

After running the main chapter code, work through the chapter's exercises and compare your results with the solution notebooks in each chapter directory or [Appendix C](../appendix-C/README.md).

&nbsp;
### 4) Review notes and explore bonus modules

Once you have completed a chapter and its exercises, revisit any open questions and explore the bonus modules (such as KV caching, GQA, MLA, MoE, LoRA, or DPO) to extend **ForgeLM** in your own experiments.
