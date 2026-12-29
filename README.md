# Mac AI Desktop Agent

A Python project using OpenAI, LangChain, LangGraph, Streamlit, and Zsh.

## Features

- Normal questions are answered directly by the LLM.
- Mac action requests can call an approved Zsh tool.
- Terminal interface (`main.py`).
- Streamlit chat interface (`app.py`).
- Jupyter notebook walkthrough (`notebooks/agent_demo.ipynb`).

## 1. Create environment

```zsh
cd mac-ai-desktop-agent
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install --upgrade pip
python3 -m pip install -r requirements.txt
```

## 2. Configure API key

```zsh
cp .env.example .env
nano .env
```

Add your OpenAI API key to `.env`. Never commit or share this file.

## 3. Run terminal version

```zsh
python3 main.py
```

## 4. Run Streamlit version

```zsh
streamlit run app.py
```

## 5. Open notebook

```zsh
jupyter lab notebooks/agent_demo.ipynb
```

## Safety limitations

The Zsh tool uses an allowlist. It does not support arbitrary shell scripts,
pipes, redirects, wildcards, deletion, or unrestricted filesystem access.
File and folder creation is limited to `~/Desktop/AI_Agent_Workspace`.
Review all code before enabling additional commands.
