# Copyright (c) Sebastian Raschka under Apache License 2.0 (see LICENSE.txt).
# ForgeLLM / ForgeLM offline attention unit tests

import torch
from llms_from_scratch.ch03 import (
    SelfAttention_v1,
    SelfAttention_v2,
    CausalAttention,
    MultiHeadAttention,
)


def test_self_attention_v1_shape():
    torch.manual_seed(0)
    x = torch.randn(6, 4)
    attn = SelfAttention_v1(d_in=4, d_out=3)
    out = attn(x)
    assert out.shape == (6, 3)


def test_self_attention_v2_shape():
    torch.manual_seed(0)
    x = torch.randn(6, 4)
    attn = SelfAttention_v2(d_in=4, d_out=3, qkv_bias=True)
    out = attn(x)
    assert out.shape == (6, 3)


def test_causal_attention_shape():
    torch.manual_seed(0)
    x = torch.randn(2, 6, 4)
    attn = CausalAttention(d_in=4, d_out=3, context_length=8, dropout=0.0)
    out = attn(x)
    assert out.shape == (2, 6, 3)


def test_multihead_attention_shape():
    torch.manual_seed(0)
    x = torch.randn(2, 6, 8)
    mha = MultiHeadAttention(d_in=8, d_out=8, context_length=8, dropout=0.0, num_heads=2)
    out = mha(x)
    assert out.shape == (2, 6, 8)
