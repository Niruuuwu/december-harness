# ROADMAP

Mark [x] when a stage is done AND logged in DECISIONS.md + LEARNING_LOG.md.

## Part 1: Base harness
- [x] 0. Mental model: LLM vs harness, ReAct loop, where decisions live
- [ ] 1. One bare LLM call (no tools); see what the model can't do alone
- [ ] 2. Tool schemas: how the model "asks" for an action (function calling)
- [ ] 3. Core agent loop: stop conditions, max steps, error handling
- [ ] 4. File tools: list_files, read_file, write_file / edit_file
- [ ] 5. run_command + safety: workspace limits, allowlist, confirm-before-run
- [ ] 6. System prompt and project rules (AGENTS.md style)
- [ ] 7. Context management: what's in the window, truncation, summarizing
- [ ] 8. Logging and traces: record every step
- [ ] 9. Evals: 5-10 small tasks with pass/fail tests

## Part 2: Layers real agents add (one per stage, each with a decision log entry)
- [ ] 10. Diff-based edits + git checkpoints / undo
- [ ] 11. Search tools (grep / code search)
- [ ] 12. Context compaction (token counting, summarizing old turns)
- [ ] 13. Reliability: retries, loop detection, cost/token budgets
- [ ] 14. Plan-then-execute mode
- [ ] 15. Bigger eval suite (15-20 tasks): pass rate, steps, cost per run
- [ ] 16. MCP client
- [ ] 17. Subagents (e.g. researcher + coder)
- [ ] 18. Multi-provider support; compare models on the eval suite
- [ ] 19. Compare with OpenCode / Claude Code: what do they add and why?
- [ ] 20. (Optional) Rebuild the same agent in LangGraph or LangChain; run the same evals; compare what the framework hides vs. gives you

## Current stage
Stage 1
