# ForgeLLM Troubleshooting Guide

This guide collects common issues and setup tips encountered while working with **ForgeLLM** and building **ForgeLM**.

---

## Keeping Personal Notebook Changes Clean

Notebook files (`.ipynb`) are JSON files, so Git diffs and merge conflicts can be hard to read. To keep your experiments separate from the core **ForgeLM** notebooks:

- Copy a notebook before modifying it, for example from `ch02.ipynb` to `ch02_experiments.ipynb`.
- Keep your scratch notebooks in a separate folder or on your own local branch.
- If you merge edited notebooks with Git, consider installing `nbdime` for notebook-aware diffs and merge tools:

```bash
pip install nbdime
nbdime config-git --enable
```

---

## Apple Silicon and MPS Support

Some **ForgeLM** notebooks and scripts use `cuda` when available and otherwise fall back to `cpu`, without selecting Apple's `mps` backend. This omission is intentional in several places because older PyTorch/MPS versions can produce unstable or slightly different numerical results during training and finetuning.

If you are using an Apple Silicon Mac and see diverging losses, sharp loss spikes, or unexpected generated text, rerun the example on `cpu` first. For faster training with consistent behavior, use `cuda` on a local or cloud NVIDIA GPU.

Newer PyTorch versions may improve MPS behavior, and you can experiment with `mps` locally if you validate the results carefully. Keep in mind that CUDA-specific options such as `pin_memory=True`, `torch.compile`, and DDP/multi-GPU code may need separate guards.
