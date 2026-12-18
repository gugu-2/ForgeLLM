# ForgeLM Core Package (`llms-from-scratch`)

This optional local Python package lets you conveniently import **ForgeLM** building blocks across chapters and experiments in **ForgeLLM**.

---

## Installation

### Local Editable Install

To install the package from this local workspace so that any edits you make are reflected immediately during development:

```bash
pip install -e .
```

> **Note:** With `uv`, use:

```bash
uv add --editable . --dev
```

---

## Using the Package

Once installed, you can verify the **ForgeLM** package metadata:

```python
import llms_from_scratch
print(llms_from_scratch.__project__, llms_from_scratch.__product__, llms_from_scratch.__version__)
```

And import **ForgeLM** components from any chapter using:

```python
from llms_from_scratch.ch02 import GPTDatasetV1, create_dataloader_v1

from llms_from_scratch.ch03 import (
    SelfAttention_v1,
    SelfAttention_v2,
    CausalAttention,
    MultiHeadAttentionWrapper,
    MultiHeadAttention,
    PyTorchMultiHeadAttention # Bonus: Faster variant using PyTorch's scaled_dot_product_attention
)

from llms_from_scratch.ch04 import (
    LayerNorm,
    GELU,
    FeedForward,
    TransformerBlock,
    GPTModel,
    GPTModelFast, # Bonus: Faster variant using PyTorch's scaled_dot_product_attention
    generate_text_simple
)

from llms_from_scratch.ch05 import (
    generate,
    train_model_simple,
    evaluate_model,
    generate_and_print_sample,
    assign,
    load_weights_into_gpt,
    text_to_token_ids,
    token_ids_to_text,
    calc_loss_batch,
    calc_loss_loader,
    plot_losses,
    download_and_load_gpt2
)

from llms_from_scratch.ch06 import (
    download_and_unzip_spam_data,
    create_balanced_dataset,
    random_split,
    SpamDataset,
    calc_accuracy_loader,
    evaluate_model,
    train_classifier_simple,
    plot_values,
    classify_review
)

from llms_from_scratch.ch07 import (
    download_and_load_file,
    format_input,
    InstructionDataset,
    custom_collate_fn,
    check_if_running,
    query_model,
    generate_model_scores
)

from llms_from_scratch.appendix_a import NeuralNetwork, ToyDataset

from llms_from_scratch.appendix_d import find_highest_gradient, train_model
```

---

### GPT-2 KV Cache Variant (Bonus Material)

```python
from llms_from_scratch.kv_cache.gpt2 import GPTModel
from llms_from_scratch.kv_cache.generate import generate_text_simple
```

For more information about KV caching, see the [KV cache README](../../ch04/03_kv-cache).

---

### Llama 3 (Bonus Material)

```python
from llms_from_scratch.llama3 import (
    load_weights_into_llama,
    Llama3Model,
    Llama3ModelFast,
    Llama3Tokenizer,
    ChatFormat,
    clean_text
)

# KV cache drop-in replacements
from llms_from_scratch.kv_cache.llama3 import Llama3Model
from llms_from_scratch.kv_cache.generate import generate_text_simple
```

For `llms_from_scratch.llama3` usage information, see [this bonus section](../../ch05/07_gpt_to_llama/README.md).

For more information about KV caching, see the [KV cache README](../../ch04/03_kv-cache).

---

### Qwen3 (Bonus Material)

```python
from llms_from_scratch.qwen3 import (
    load_weights_into_qwen,
    Qwen3Model,
    Qwen3Tokenizer,
)

# KV cache drop-in replacements
from llms_from_scratch.kv_cache.qwen3 import Qwen3Model
from llms_from_scratch.kv_cache.generate import (
    generate_text_simple,
    generate_text_simple_stream
)

# KV cache drop-in replacements with batched inference support
from llms_from_scratch.kv_cache_batched.generate import (
    generate_text_simple,
    generate_text_simple_stream
)
from llms_from_scratch.kv_cache_batched.qwen3 import Qwen3Model
```

For `llms_from_scratch.qwen3` usage information, see [this bonus section](../../ch05/11_qwen3/README.md).

For more information about KV caching, see the [KV cache README](../../ch04/03_kv-cache).
