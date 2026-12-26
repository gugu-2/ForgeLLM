# Copyright (c) Sebastian Raschka under Apache License 2.0 (see LICENSE.txt).
# ForgeLLM / ForgeLM offline generation unit tests

import torch
from llms_from_scratch.ch04 import GPTModel
from llms_from_scratch.ch05 import generate


def _tiny_model():
    cfg = {
        "vocab_size": 32,
        "context_length": 8,
        "emb_dim": 16,
        "n_heads": 2,
        "n_layers": 1,
        "drop_rate": 0.0,
        "qkv_bias": False,
    }
    model = GPTModel(cfg)
    model.eval()
    return model


def test_generate_greedy():
    torch.manual_seed(0)
    model = _tiny_model()
    idx = torch.randint(0, 32, (1, 3))
    out = generate(model, idx=idx, max_new_tokens=4, context_size=8, temperature=0.0)
    assert out.shape == (1, 7)


def test_generate_top_k_sampling():
    torch.manual_seed(0)
    model = _tiny_model()
    idx = torch.randint(0, 32, (1, 3))
    out = generate(model, idx=idx, max_new_tokens=4, context_size=8, temperature=1.0, top_k=5)
    assert out.shape == (1, 7)
