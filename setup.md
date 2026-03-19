# Setup Guide

This guide explains how to set up the environment for the Offline Customer Support Chatbot.

## Prerequisites
1. **Ollama**: Download and install Ollama from the [official website](https://ollama.com). Ensure it is running.
2. **Python**: Ensure Python 3.8+ is installed on your system.

## Setup Instructions

### 1. Download the Llama 3.2 3B Model
Open a terminal and pull the model using Ollama:
```bash
ollama pull llama3.2:3b
```

### 2. Create a Python Virtual Environment
Navigate to the project directory and run:
```bash
python -m venv venv
```

### 3. Activate the Environment
- **Windows**: `venv\Scripts\activate`
- **macOS/Linux**: `source venv/bin/activate`

### 4. Install Dependencies
Install the required Python packages:
```bash
pip install requests datasets
```

### 5. Run the Chatbot
You are now ready to evaluate the chatbot's responses:
```bash
python chatbot.py
```
This script will interact with local Ollama to evaluate 20 e-commerce specific queries and save the results in `eval/results.md`.
