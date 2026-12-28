---
title: How much RAM does a Python AI agent use? Measured, with server costs
seoTitle: How much RAM does a Python AI agent use? Measured
description: Measured memory for FastAPI, the OpenAI and Anthropic SDKs, LangGraph and Chroma, then what a server that size costs on DigitalOcean and Hostinger over two years.
date: 2026-12-29
order: 2
---
If your agent calls a hosted model such as Claude or GPT, the model runs on someone else's computer. Your server only runs Python, and that needs less memory than most hosting guides suggest.

These are measurements of one Python process after loading each set of libraries:

| What's loaded | Memory |
|---|---|
| Bare Python | 11 MB |
| FastAPI and uvicorn | 43 MB |
| FastAPI and the OpenAI SDK | 66 MB |
| FastAPI and the Anthropic SDK | 108 MB |
| FastAPI, LangGraph and LangChain OpenAI | 114 MB |
| The LangGraph row, plus Chroma holding 10,000 vectors | 367 MB |

Each figure is the median of five runs on Linux with Python 3.13. It is an idle baseline: your own data, open requests and extra workers come on top. Run it on your own machine with [the script](/blog/measure.py).

## What size to rent

- **1 GB** is enough for one small agent that calls a hosted model. It gets tight when you build Docker images on the server.
- **2 GB** is a comfortable start with a small database or vector store alongside.
- **4 GB** makes sense once you run several workers, Postgres and a queue together.
- **8 GB or more** is for running a small model on the server itself, slowly, on the CPU. Check the [memory calculator](/blog/llm-context-length-memory-calculator/) first.

Uvicorn starts a full copy of your app for each worker. Four workers of the LangGraph row take about 460 MB before the first request.

## What that costs

DigitalOcean bills by the hour. Hostinger's lowest price needs 24 months paid upfront. List prices, before tax, checked on 28 December 2026:

| Server | Size | You pay | 24 months |
|---|---|---|---|
| [DigitalOcean](aff:digitalocean-droplets) Basic | 1 GB, 1 vCPU | $6 a month | $144 |
| DigitalOcean Basic | 2 GB, 1 vCPU | $12 a month | $288 |
| DigitalOcean Basic | 4 GB, 2 vCPU | $24 a month | $576 |
| DigitalOcean Basic | 8 GB, 4 vCPU | $48 a month | $1,152 |
| [Hostinger](aff:hostinger-vps) KVM 1 | 4 GB, 1 vCPU | Upfront | $155.76 |
| Hostinger KVM 2 | 8 GB, 2 vCPU | Upfront | $215.76 |

Hostinger's prices go up at renewal: KVM 1 from $6.49 to $11.99 a month, and KVM 2 from $8.99 to $14.99.

## The break-even point

Hostinger is much cheaper per gigabyte, but only if you keep the server.

Its KVM 1 costs $155.76 on day one. A 2 GB DigitalOcean server reaches that total after 13 months. A 4 GB one gets there in about six and a half months, though it has a second vCPU.

For a weekend test, it isn't close. A 2 GB DigitalOcean server costs $0.01786 an hour, so 48 hours comes to $0.86. Delete the server when you finish, because one that is only switched off still costs money.

## Which one to pick

- **Still experimenting:** DigitalOcean, by the hour. Most side projects don't last 13 months, and paying upfront is a bet that yours will.
- **Running something you know you'll keep:** Hostinger KVM 1 or KVM 2. You get more memory for the money.
- **Lowest price for a steady server:** look at Hetzner too. [One comparison](https://findstack.com/resources/hetzner-vs-digitalocean-for-openclaw) found DigitalOcean cost 5.2 times as much for the same cores and memory. Check that its regions suit your users.
- **Runs a few times a day:** you may not need a server at all. A scheduled serverless function may cost nothing at that volume.

## Before you put an agent on a server

Set a spending limit with your model provider first. A loop that keeps calling a paid API can cost more in a night than the server does in a year. Keep API keys in environment variables, and don't expose the agent's port without a login in front of it.
