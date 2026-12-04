# AI Nurse Admin Assistant Guide

Substantive beginner manual for nurse educators on using AI for administrative tasks: scheduling prep, documentation summaries, shift handovers, and patient follow-up framing.

**Step-by-step local LLM setup with Ollama, privacy-first workflows, prompt templates, and sample outputs.**

## Usage

```bash
# Install Ollama
curl -fsSL https://ollama.com/install.sh | sh

# Pull a lightweight model
ollama pull phi3

# Start the Ollama server
ollama serve

# Run the provided prompt templates
 ollama run phi3 "You are a nurse educator helping with shift handovers. Summarize this patient care data: ..."
```

See the `docs/` directory for full guides. See `website/` for the static HTML site.

**Credits:** Asdale Dynamics, LLC

**License:** MIT