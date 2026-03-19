# Offline Customer Support Chatbot

This repository contains the implementation of a functional offline customer support chatbot for an e-commerce context, leveraging **Ollama** and the local **Llama 3.2 (3B)** model.

## Overview
The goal of this project is to explore the feasibility of routing customer service interactions to a large language model (LLM) running entirely on a local machine, which circumvents data privacy concerns and reduces cloud API costs.

The objective involves building a chatbot that processes customer queries using two different prompting strategies:
1. **Zero-shot prompting:** Giving the AI standard instructions and a user query.
2. **One-shot prompting:** Supplying a single ideal example interaction prior to the user query.

## Files Structure
- `chatbot.py`: The Python script that runs the evaluation loops.
- `prompts/`: Contains the zero-shot and one-shot prompt templates.
- `eval/`: Contains the `results.md` Markdown table logging all 40 responses.
- `report.md`: Contains an analysis of the experiments and the zero/one-shot comparisons.
- `setup.md`: Contains the environment setup guide.

See `setup.md` to get started.
