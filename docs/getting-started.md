# Getting Started: Local AI for Nurse Educators

Welcome to the AI Nurse Admin Assistant Guide. This manual is designed for nurse educators who want to incorporate local, privacy-preserving AI into their administrative workflow — no cloud APIs, no PHI leakage, and no coding background required.

## Why Local AI?

- **Privacy-first**: No patient data leaves your machine. Ollama runs locally, so Protected Health Information (PHI) never touches third-party servers.
- **Offline capable**: Works during flights, in network-restricted hospital environments, or anywhere without internet.
- **Free forever**: After installing Ollama and pulling a model, there are no per-token costs.

## Step 1: Install Ollama

```bash
# Download and install Ollama for your OS
curl -fsSL https://ollama.com/install.sh | sh

# Verify installation
ollama --version
```

## Step 2: Pull a Lightweight Model

We recommend **Phi-3-mini** — it's fast, runs on consumer hardware, and produces high-quality administrative text.

```bash
ollama pull phi3
```

## Step 3: Start the Ollama Server

```bash
ollama serve
```

The server will run at `http://localhost:11434` by default. Keep this running in a terminal while you work.

## Step 4: Test Your Installation

```bash
ollama run phi3 "Summarize this shift handover in 3 bullet points: Patient transferred to med-surg, vital signs stable, new medication started at 1400."
```

You should see the model generate a concise summary right in your terminal.

## Step 5: Explore the Prompt Templates

See `docs/prompt-templates.md` for ready-to-use prompts built specifically for nurse educator administrative tasks.

## Next Steps

- Read the prompt templates documentation.
- Customize prompts for your specific workflows (scheduling, documentation, shift handovers, patient follow-up).
- Share the guides with colleagues — all content is CC-0 or MIT-licensed for remixing.