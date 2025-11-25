# LangGraph First Agent

A simple console application demonstrating LangGraph with a Diogenes-themed AI agent.

## Table of Contents
- [Setup](#setup)
- [Configuration](#configuration)
- [Running the Application](#running-the-application)

## Setup

1. **Create a virtual environment**
```bash
python3 -m venv venv && source venv/bin/activate
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

## Configuration

Create a `.env` file in the project root:

**For OpenAI:**
```env
OPENAI_API_KEY=your-openai-api-key-here
LLM_PROVIDER=openai
```

**For Anthropic:**
```env
ANTHROPIC_API_KEY=your-anthropic-api-key-here
LLM_PROVIDER=anthropic
```

## Running the Application

```bash
python main.py
```

Type `exit` or `quit` to end the conversation.
