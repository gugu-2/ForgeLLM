# Copyright (c) Sebastian Raschka under Apache License 2.0 (see LICENSE.txt).
# ForgeLLM / ForgeLM offline attention unit tests

import torch
from llms_from_scratch.ch03 import SelfAttention_v1, SelfAttention_v2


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
