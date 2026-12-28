---
title: LLM context length memory calculator: what a longer prompt costs in RAM
seoTitle: LLM context length memory calculator (KV cache)
description: A model that fits at 8k tokens can run out of memory at 32k. Work out the RAM for weights and context, with a calculator and the formula behind it.
date: 2026-12-29
order: 1
scripts: calc-memory.js
---
A model's download size tells you only half of what it needs. The other half is the context: every token in the conversation takes memory, and it adds up faster than most people expect.

Llama 3.1 8B at 4-bit takes about 4.6 GB for its weights. Give it 32,000 tokens of context and it needs another 4 GB. At its full 128,000 tokens, the context alone takes 16 GB, more than three times the model itself.

<form class="calc" id="memory-calc" onsubmit="return false">
<div class="calc-grid">
<label>Model<select id="m-preset">
<option value="llama-3.1-8b">Llama 3.1 8B</option>
<option value="llama-3.2-1b">Llama 3.2 1B</option>
<option value="llama-3.2-3b">Llama 3.2 3B</option>
<option value="qwen2.5-14b">Qwen2.5 14B</option>
<option value="llama-3.1-70b">Llama 3.1 70B</option>
<option value="custom">Another model</option>
</select></label>
<label>Precision<select id="m-bits">
<option value="4.9">Q4_K_M (about 4.9 bits)</option>
<option value="5.7">Q5_K_M (about 5.7 bits)</option>
<option value="8.5">Q8_0 (about 8.5 bits)</option>
<option value="16">16-bit</option>
</select></label>
<label>Context length, in tokens<input id="m-ctx" type="number" min="1" step="1" value="8192" inputmode="numeric"></label>
</div>
<details><summary>Model details</summary>
<div class="calc-grid">
<label>Parameters, in billions<input id="m-params" type="number" min="0.01" step="any" value="8.03" inputmode="decimal"></label>
<label>Layers<input id="m-layers" type="number" min="1" step="1" value="32" inputmode="numeric"></label>
<label>Key/value heads<input id="m-kv" type="number" min="1" step="1" value="8" inputmode="numeric"></label>
<label>Size of each head<input id="m-head" type="number" min="1" step="1" value="128" inputmode="numeric"></label>
</div>
</details>
<output for="m-preset m-bits m-ctx m-params m-layers m-kv m-head"><span class="calc-total" id="m-total"></span><p class="calc-detail" id="m-detail"></p></output>
</form>

GB here means the same as on a RAM label (2<sup>30</sup> bytes). The context is counted at 16-bit, which is the usual default.

## The formula

**Weights** = parameters × bits per weight ÷ 8

**Context** = 2 × layers × key/value heads × head size × 2 bytes × tokens

The first 2 is there because the model stores a key and a value for each token. The second is the two bytes in a 16-bit number. This store is called the KV cache.

For Llama 3.1 8B that is 2 × 32 × 8 × 128 × 2 = 131,072 bytes, or 128 KB for every token. So 8,192 tokens cost exactly 1 GB.

## How it adds up

Context memory alone, on top of the weights:

| Model | Weights at Q4_K_M | 8k tokens | 32k tokens | 128k tokens |
|---|---|---|---|---|
| Llama 3.2 1B | 0.7 GB | 0.3 GB | 1.0 GB | 4.0 GB |
| Llama 3.2 3B | 1.8 GB | 0.9 GB | 3.5 GB | 14.0 GB |
| Llama 3.1 8B | 4.6 GB | 1.0 GB | 4.0 GB | 16.0 GB |
| Qwen2.5 14B | 8.4 GB | 1.5 GB | 6.0 GB | 24.0 GB |
| Llama 3.1 70B | 40.3 GB | 2.5 GB | 10.0 GB | 40.0 GB |

The 3B row is the surprising one. It has well under half the parameters of the 8B model but needs almost as much memory per token, because the cache depends on layers and heads, not on parameter count.

## What this means on a 16 GB Mac

A Mac shares its memory between the system and the GPU, and macOS holds some back. On my 16 GB MacBook Air (M5), MLX can use about 11.8 GB, and [a test on an M4 Mac mini](https://levelup.gitconnected.com/a-16gb-mac-mini-gives-local-ai-11-8gb-not-16-googles-12b-model-still-fit-with-4-6gb-left-43965e5f1a73) got the same. [Another write-up](https://pub.towardsai.net/is-a-16gb-mac-mini-enough-for-local-llms-m6-2026-efd2a80ca3d1) puts it at 10.7 GB. llama.cpp prints your own figure at startup, as `recommendedMaxWorkingSetSize`.

Take the lower number and leave 0.5 GB for the runtime:

- **Llama 3.1 8B at Q4_K_M** leaves room for roughly 46,000 tokens.
- **Qwen2.5 14B at Q4_K_M** leaves room for fewer than 10,000 tokens.

Both "run on 16 GB". Only one of them can read a long document.

## When you run out

Try these in order, cheapest first:

1. **Set a smaller context.** Many tools reserve the whole context at startup, whether you use it or not.
2. **Store the cache at 8-bit.** llama.cpp has `--cache-type-k` and `--cache-type-v` for this. It roughly halves the context memory. Check the output quality on your own prompts.
3. **Use a smaller model** before dropping below 4-bit.
4. **Rent a bigger GPU for the few jobs that need it.** A 24 GB or 48 GB card by the hour on [Runpod](aff:runpod) costs far less than new hardware if you need it a few times a month. The [fine-tuning cost calculator](/blog/qlora-fine-tuning-cost-calculator/) shows how to price a session.

## Using the calculator for a newer model

Choose "Another model", open "Model details", and look up these values in the model's `config.json` on Hugging Face. The parameter count is on the model page.

- Layers: `num_hidden_layers`
- Key/value heads: `num_key_value_heads`
- Size of each head: `head_dim`, or `hidden_size` ÷ `num_attention_heads` if it isn't listed

Some newer models use sliding-window attention or other designs that store less. For those, treat the result as an upper limit.

Training is a different sum, because the batch takes most of the memory. I measured that when I [trained a small GPT on the same laptop](/blog/train-gpt-from-scratch-macbook-air/).
