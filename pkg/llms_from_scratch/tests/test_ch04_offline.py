# Copyright (c) Sebastian Raschka under Apache License 2.0 (see LICENSE.txt).
# ForgeLLM / ForgeLM offline model component unit tests

import torch
from llms_from_scratch.ch04 import LayerNorm, GELU, FeedForward, TransformerBlock, GPTModel, generate_text_simple


def test_layernorm_zero_mean_unit_var():
    torch.manual_seed(0)
    x = torch.randn(2, 5, 16)
    ln = LayerNorm(emb_dim=16)
    out = ln(x)
    assert out.shape == x.shape
    assert torch.allclose(out.mean(dim=-1), torch.zeros(2, 5), atol=1e-5)


def test_gelu_shape_and_zero():
    gelu = GELU()
    x = torch.tensor([[0.0, 1.0, -1.0]])
    out = gelu(x)
    assert out.shape == x.shape
    assert torch.isclose(out[0, 0], torch.tensor(0.0), atol=1e-6)


def test_feedforward_shape():
    torch.manual_seed(0)
    cfg = {"emb_dim": 16}
    ff = FeedForward(cfg)
    x = torch.randn(2, 5, 16)
    out = ff(x)
    assert out.shape == x.shape


def test_transformer_block_shape():
    torch.manual_seed(0)
    cfg = {
        "emb_dim": 16,
        "context_length": 8,
        "n_heads": 2,
        "drop_rate": 0.0,
        "qkv_bias": False,
    }
    block = TransformerBlock(cfg)
    x = torch.randn(2, 5, 16)
    out = block(x)
    assert out.shape == x.shape


def test_gpt_model_forward_shape():
    torch.manual_seed(0)
    cfg = {
        "vocab_size": 32,
        "context_length": 8,
        "emb_dim": 16,
        "n_heads": 2,
        "n_layers": 2,
        "drop_rate": 0.0,
        "qkv_bias": False,
    }
    model = GPTModel(cfg)
    idx = torch.randint(0, 32, (2, 5))
    logits = model(idx)
    assert logits.shape == (2, 5, 32)


def test_generate_text_simple_length():
    torch.manual_seed(0)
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
    idx = torch.randint(0, 32, (1, 3))
    out = generate_text_simple(model, idx=idx, max_new_tokens=4, context_size=8)
    assert out.shape == (1, 7)
