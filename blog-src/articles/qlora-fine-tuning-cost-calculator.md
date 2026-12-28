---
title: QLoRA fine-tuning cost calculator: price your own run
seoTitle: QLoRA fine-tuning cost calculator: price your run
description: Published fine-tuning costs vary widely because datasets do. Use your token count, measured speed and GPU rate to price your own run before you start.
date: 2026-12-29
order: 3
scripts: calc-gpu.js
---
Search for the cost of fine-tuning an 8B model and you will find figures from under a dollar to about $20. They can all be right, because each one assumes a different dataset. The useful number is the one for yours, and you can get it with a two-minute test.

<form class="calc" id="gpu-calc" onsubmit="return false">
<div class="calc-grid">
<label>Tokens in your dataset<input id="g-tokens" type="number" min="1" step="any" value="2000000" inputmode="numeric"></label>
<label>Passes over the data (epochs)<input id="g-epochs" type="number" min="0.1" step="any" value="3" inputmode="decimal"></label>
<label>Training speed, tokens per second<input id="g-tps" type="number" min="1" step="any" value="1500" inputmode="numeric"></label>
<label>Setup and download time, in hours<input id="g-setup" type="number" min="0" step="any" value="1" inputmode="decimal"></label>
<label>GPU price per hour, in dollars<input id="g-rate" type="number" min="0.01" step="any" value="0.89" inputmode="decimal"></label>
</div>
<output for="g-tokens g-epochs g-tps g-setup g-rate"><span class="calc-total" id="g-total"></span><p class="calc-detail" id="g-detail"></p></output>
</form>

The starting speed of 1,500 tokens per second is a placeholder, not a benchmark. Replace it with your own, as below. Storage is usually billed on top.

## Get your real speed first

1. Start the GPU and load your model, dataset and settings exactly as you plan to use them.
2. Train for 20 steps.
3. Work out batch size × gradient accumulation steps × average tokens per example × 20, then divide by the seconds it took.

Leave padding out of the token count, or the speed will look better than it is. Put the result in the calculator, and you know the price before you commit to the full run.

## Which GPU you need

The method decides the memory. These are estimates for an 8B model:

| Method | What it stores | Rough memory |
|---|---|---|
| Full fine-tuning | 16-bit weights, gradients and optimizer state | 96 GB or more |
| LoRA | 16-bit weights, plus small trainable adapters | 16 GB plus working memory |
| QLoRA | 4-bit weights, plus small trainable adapters | 5 GB plus working memory |

Full fine-tuning needs about 12 bytes per parameter: 2 for the weight, 2 for its gradient and 8 for the Adam optimizer. Eight billion of those is 96 GB before any data goes through.

QLoRA skips most of that, so an 8B run usually fits on a 24 GB card. Working memory grows with batch size and sequence length. If you run out, lower the batch size and raise gradient accumulation to match.

## What a GPU costs per hour

On-demand prices from [Runpod](aff:runpod), checked on 28 December 2026:

| GPU | Memory | Price per hour |
|---|---|---|
| RTX A5000 | 24 GB | $0.27 |
| RTX 3090 | 24 GB | $0.50 |
| A40 | 48 GB | $0.59 |
| RTX 4090 | 24 GB | $0.89 |
| RTX 5090 | 32 GB | $1.39 |

Marketplaces such as Vast.ai are often cheaper for the same card. The machines belong to many different owners, so keep private data off them.

The cheapest hourly rate isn't always the cheapest run. An RTX 4090 costs about 3.3 times as much per hour as an A5000, so it only wins if it trains more than 3.3 times as fast on your job. The 20-step test tells you that too.

## The bill that surprises people

It's rarely the training. It's the GPU left on afterwards. At $0.89 an hour, a forgotten RTX 4090 costs $21.36 a day and about $641 over 30 days.

- Add a command that shuts the machine down when training ends.
- Save checkpoints to storage that outlives the machine.
- Load a small, fixed amount of credit instead of turning on automatic top-ups.

## When a laptop is enough

If you want to learn how training works, you don't need to rent anything. I [trained a 30-million-parameter GPT on a MacBook Air](/blog/train-gpt-from-scratch-macbook-air/) in 11 hours, and it peaked at 5.7 GB of memory.

Rent when the model no longer fits in memory, or when a run takes so long that you stop trying new ideas. To see what fits on your own machine, use the [memory calculator](/blog/llm-context-length-memory-calculator/).
