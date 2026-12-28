---
title: I trained a GPT from scratch on a 16 GB MacBook Air. It took 11 hours
seoTitle: Training a GPT from scratch on a MacBook Air: real results
description: A 30-million-parameter GPT trained on a 16 GB M5 MacBook Air: real speed, memory use and loss, the crash that came first, and what the model learned.
date: 2026-12-29
order: 0
scripts: chart-loss.js
---
You can train a small language model on a MacBook Air. Mine has 30 million parameters, and one overnight run took it from random noise to short, readable stories.

It never learned to answer "How are you?", though, and the obvious explanation turned out not to be the whole story.

<table><tbody>
<tr><td>Laptop</td><td>MacBook Air, M5, 16 GB</td></tr>
<tr><td>Framework</td><td>MLX, Apple's machine learning library</td></tr>
<tr><td>Model</td><td>29.6M parameters: 8 layers, 512 wide, 8 heads</td></tr>
<tr><td>Context</td><td>512 tokens</td></tr>
<tr><td>Data</td><td>TinyStories V2, 542 million tokens</td></tr>
<tr><td>Training</td><td>60,000 steps, 492 million tokens</td></tr>
<tr><td>Time</td><td>11 hours 7 minutes</td></tr>
<tr><td>Average speed</td><td>About 12,300 tokens a second</td></tr>
<tr><td>Peak memory</td><td>5.7 GB</td></tr>
</tbody></table>

[TinyStories](https://huggingface.co/datasets/roneneldan/TinyStories) is a set of short, simple children's stories, made so that small models can learn proper English. A model this small wouldn't get nearly as far on ordinary web pages.

## The first attempt crashed

I started with a batch of 32 sequences, and the run died before printing its first progress line. It had run out of memory.

The fix was to halve the batch to 16 and double the steps from 30,000 to 60,000. The model still saw the same 492 million tokens, and memory peaked at 5.7 GB.

The weights, gradients and optimizer state for 30 million parameters come to less than 0.5 GB of that. Nearly everything else is working memory for the batch. So when training runs out of memory, cut the batch before you shrink the model.

## How the loss fell

<figure class="chart" id="loss-chart">
<figcaption>Validation loss, measured every 2,000 steps. Lower is better.</figcaption>
<div class="chart-plot"></div>
<details><summary>See the numbers</summary>
<table><thead><tr><th>Step</th><th>Validation loss</th></tr></thead><tbody>
<tr><td>2,000</td><td>2.119</td></tr>
<tr><td>4,000</td><td>1.792</td></tr>
<tr><td>6,000</td><td>1.662</td></tr>
<tr><td>8,000</td><td>1.624</td></tr>
<tr><td>10,000</td><td>1.554</td></tr>
<tr><td>12,000</td><td>1.526</td></tr>
<tr><td>14,000</td><td>1.494</td></tr>
<tr><td>16,000</td><td>1.466</td></tr>
<tr><td>18,000</td><td>1.459</td></tr>
<tr><td>20,000</td><td>1.413</td></tr>
<tr><td>22,000</td><td>1.384</td></tr>
<tr><td>24,000</td><td>1.393</td></tr>
<tr><td>26,000</td><td>1.368</td></tr>
<tr><td>28,000</td><td>1.383</td></tr>
<tr><td>30,000</td><td>1.384</td></tr>
<tr><td>32,000</td><td>1.376</td></tr>
<tr><td>34,000</td><td>1.349</td></tr>
<tr><td>36,000</td><td>1.335</td></tr>
<tr><td>38,000</td><td>1.308</td></tr>
<tr><td>40,000</td><td>1.304</td></tr>
<tr><td>42,000</td><td>1.280</td></tr>
<tr><td>44,000</td><td>1.262</td></tr>
<tr><td>46,000</td><td>1.298</td></tr>
<tr><td>48,000</td><td>1.244</td></tr>
<tr><td>50,000</td><td>1.245</td></tr>
<tr><td>52,000</td><td>1.245</td></tr>
<tr><td>54,000</td><td>1.243</td></tr>
<tr><td>56,000</td><td>1.257</td></tr>
<tr><td>58,000</td><td>1.219</td></tr>
<tr><td>60,000</td><td>1.242</td></tr>
</tbody></table>
</details>
</figure>

Most of the learning came early. Loss fell from 2.12 at step 2,000 to 1.55 at step 10,000, about two hours in.

From step 24,000 to 32,000 it hovered between 1.37 and 1.39 and looked finished. It wasn't. As the learning rate dropped, the loss slid again, down to 1.22 at step 58,000. Stopping at the plateau would have missed that.

## What it learned, and when

At every checkpoint I asked the same six questions with the same random seeds, so any change came from training and not luck. The model only knows stories, so each question was dressed up as one: Tom says something, and Lily replies.

| Tom asks | Lily after 4,000 steps | Lily after 60,000 steps |
|---|---|---|
| What is your name? | "I am Tom. I am a fairy!" | "My name is Lily!" |
| Where is my teddy bear? | "I don't know. Maybe it's a joke." | "I don't know. Let's look for it." |
| Why are you sad? | "I lost my toy. It is my favorite toy." | "I lost my toy. I hope I can find it." |
| How are you? | "I am a cat. I am lost. I can't find my way home." | "I am good at reading." |

Getting her own name right took somewhere between 12,000 and 20,000 steps. Answering the "where" question took about 30,000.

## Why "How are you?" never worked

My first guess was that the phrase is rare in children's stories, so I counted. Across 2.7 million training stories:

| Question | Times it appears |
|---|---|
| Why are you sad? | 26,073 |
| What is your name? | 6,430 |
| How are you? | 609 |
| Can I come with you? | 501 |

It is rare. But "Can I come with you?" is rarer still, and Lily handled that one from step 4,000: "Yes, let's go!"

I think the difference is how forgiving the question is. Almost any invitation in a story can be answered with "yes", so the model can lean on every other yes it has seen. "How are you?" has its own set answer. In the stories it is often some version of "I am good, thank you."

Lily got as far as "I am good" and then kept going: good at reading, good at playing, good at making things. She had learned half of it.

## What I'd do differently

- **Close Chrome and Zoom first.** Speed went from about 9,500 to 12,300 tokens a second once I did. Over a run this long, that saves about three hours.
- **Test memory before the real run.** Ten training steps on random data are enough to show the peak.
- **Keep the best checkpoint separately.** My script overwrote the file every time, so I kept step 60,000 (loss 1.242) and lost step 58,000 (1.219). The gap is small enough to be noise this time.
- **Stop the Mac from sleeping.** Start the command with `caffeinate -i` and keep it plugged in.

## How big can you go on 16 GB?

MLX can use about 11.8 GB on this Mac. I ran a short memory test on larger models, all with a batch of 16 and 512 tokens of context. The times are estimates, scaled from my real run:

| Model | Peak memory | Time for the same training |
|---|---|---|
| 30M (this one) | 5.7 GB | 11 hours, measured |
| 42M | 7.9 GB | About 16 hours |
| 65M | 9.6 GB | About 25 hours |
| 92M | 11.5 GB | About 40 hours |
| 120M | 14.9 GB | Unusable: the Mac starts swapping |

I'd try 65M next. The 92M model fits only on paper, because any other app that wants memory could crash it.

## Laptop or rented GPU?

For a model this size, the laptop wins. It finished overnight without a rental bill.

The sums change once a run takes more than a night. An RTX 4090 on [Runpod](aff:runpod) was $0.89 an hour when I checked on 28 December 2026. Even if it ran no faster than my Mac, the 25-hour run would cost about $22, and the laptop would stay free. The [cost calculator](/blog/qlora-fine-tuning-cost-calculator/) works for this too: put in your tokens and a measured speed.

If you'd rather run an existing model than train one, start with [how much memory it needs](/blog/llm-context-length-memory-calculator/).
