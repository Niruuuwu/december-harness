# LEARNING LOG

Write in your own words: what I learned, what surprised me, what I got wrong.

---

## Stage 0 — Mental model, local model setup & talking to Ollama (2026-11-29)

- **LLM vs. harness:** The LLM (`qwen3:4b`) is just a stateless function—text in, text out. It can't touch files or remember anything on its own. The harness is the Python `while` loop wrapped around it that holds the chat history, runs tools, and decides when to stop (the ReAct loop: Reason -> Act -> Observe).
- **Why `qwen3:4b` over `gemma4:e4b`:** On 16 GB shared RAM, Windows + the IDE already eat ~6–8 GB. `gemma4:e4b` is 9.6 GB, which barely leaves room for anything else and risks slowing down to a crawl via disk swap. `qwen3:4b` is ~2.5 GB, so it fits comfortably.
- **What `num_ctx` and KV cache actually are:** `num_ctx` is how many tokens the model can see at once. The KV cache is basically the model's scratchpad in RAM so it doesn't have to re-read the whole prompt from scratch for every new word—bigger `num_ctx` = bigger scratchpad in RAM. Kept `num_ctx` at default for now; we'll only lower it if RAM/speed actually chokes.
- **How Python talks to Ollama:** Ollama runs as a local server on `localhost:11434`. Picked the OpenAI-compatible `/v1/chat/completions` endpoint (Option B) instead of Ollama-only `/api/chat` or the `ollama` SDK, because it makes swapping providers/models later way easier.
- **Gotcha we hit:** Running `ollama list` in the terminal tried to launch the Ollama Windows GUI and failed; starting `ollama serve` directly got the server up on `127.0.0.1:11434` and let us pull `qwen3:4b`.
