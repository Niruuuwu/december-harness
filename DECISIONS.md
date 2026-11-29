# DECISIONS

Template (copy for each decision):

## [Stage N] Decision title
- **Date:**
- **Decision:** what are we choosing?
- **Options considered:** A / B / C
- **Chosen:**
- **Why:** (my reasoning, in my words)
- **Reversible?** yes (cheap) / no (costly)
- **Revisit trigger:** what evidence would make me change this?
- **Regret check:** how bad is it if I'm wrong?

---

## [Stage 0] Local model selection for 16 GB shared RAM
- **Date:** 2026-11-29
- **Decision:** Which local model to run for building the harness.
- **Options considered:** `gemma4:e4b` (9.6 GB, already installed) / `qwen2.5-coder:3b` (~2 GB) / `qwen3:4b` (~2.5 GB)
- **Chosen:** `qwen3:4b`
- **Why:** With 16 GB shared RAM (OS + IDE already using ~6–8 GB), a 9.6 GB model risks swapping to disk and crawling. `qwen3:4b` (~2.5 GB) leaves headroom for the KV cache and Windows. Also decided not to cap `num_ctx` down right away—only shrink it if RAM/speed actually degrades.
- **Reversible?** yes (cheap — just swap the model name string)
- **Revisit trigger:** RAM crosses ~85% or token/sec stalls during multi-step loops, or `qwen3:4b` fails tool-calling consistently in Stage 2.
- **Regret check:** Low — switching models in Ollama is one line.

## [Stage 0] Harness-to-Ollama API interface
- **Date:** 2026-11-29
- **Decision:** How `harness.py` communicates with the local Ollama server.
- **Options considered:** A (Raw HTTP to Ollama `/api/chat`) / B (OpenAI-compatible `/v1/chat/completions`) / C (Official `ollama` Python SDK)
- **Chosen:** Option B (`/v1/chat/completions`)
- **Why:** Makes switching models and providers later (Stage 18) much easier since most local and cloud providers speak the OpenAI chat completions schema.
- **Reversible?** yes (cheap — isolated to one `call_llm()` helper)
- **Revisit trigger:** If we need per-request Ollama-only knobs (like `num_ctx` or `keep_alive`) that `/v1/chat/completions` doesn't expose, or hit `/v1` tool-calling quirks in Stage 2.
- **Regret check:** Low — easy to swap the transport helper without touching the rest of the harness.

---

## IDEAS PARKING LOT
(my "what if we add X?" ideas, postponed for later)

- Tune `num_ctx` dynamically or via a custom Ollama Modelfile if 16 GB shared RAM gets tight in later stages.
