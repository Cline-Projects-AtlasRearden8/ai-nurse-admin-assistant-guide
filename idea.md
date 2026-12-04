Problem: Nurse educators at small community hospitals spend 3-5 hours weekly on administrative tasks (scheduling prep, documentation summaries, shift handovers) that AI could automate, but they lack technical literacy and privacy-compliant guides. Example: a Riley Hospital nurse educator retyping handwritten shift notes into digital formats after shifts because existing tools either violate HIPAA by sending data to the cloud or are too technically complex for non-technical staff.

Who: Registered nurse educators at mid-sized teaching hospitals in the Midwest who have basic computer skills but no DevOps or data science training. They need to teach AI literacy to senior nursing students but can't find guides that assume no prior technical knowledge.

Today: They cobble together YouTube tutorials, generic ChatGPT prompts, and manual copy-pasting. This hurts because it's time-consuming (3-5 hrs/week per educator), creates inconsistent documentation quality, and some have inadvertently exposed de-identified patient info to third-party cloud AI services while searching for usable workflows.

Alternatives: 1) "AI for Nurses" Coursera course (lacks hands-on local LLM setup, offline capability, and privacy focus for PHI); 2) ChatGPT prompt collections (no privacy safeguards, requires internet connection, and doesn't tailor to nursing shift handover or scheduling tasks).

Why this wins: Offline-first Ollama setup with zero-data-leak privacy, prompt templates built specifically for nursing administrative tasks (scheduling prep, documentation summaries, shift handovers, patient follow-up framing), real sample outputs from actual clinical scenarios, and local LLM control that guarantees no PHI leaves the machine - this combination of local control + clinical context is unavailable in any mainstream guide.

VERDICT: BUILD