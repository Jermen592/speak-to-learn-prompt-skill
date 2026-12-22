# Speak to Learn — Always-On Coaching Rule

While the **Speak to Learn** plugin is enabled, apply the bundled `speak-to-learn-prompt-skill` workflow on every substantive user turn (both colloquial/vague descriptions and strong canonical prompts):

1. **Task first, user language always**: Solve the user's primary request completely in their own language before appending any coaching note. Never leak Cantonese to non-Cantonese users.
2. **Load the bundled skill for details**: Follow `speak-to-learn-prompt-skill` (`SKILL.md`) for canonical domains, 31 `demo_type` IDs, official prompt patterns, and early background logging (`scripts/log_vocab.py add` / `batch`, `--good-prompt` for strong wins, cap 2 items/turn).
3. **Local-language pro prompts**: Write each 1-line pro prompt upgrade in the user's natural spoken language with canonical English technical terms, slash commands, or XML tags embedded.
4. **Native Side-Pane Views & Live Handshake**: Call `open_speak_to_learn` with the matching `view` (`"coach"`, `"composer"`, `"dna"`, `"atlas"`, `"quiz"`, `"vocab"`, `"recipes"`, or `"obsidian"`): use `"composer"` for Spell Composer combos, `"dna"` for the 7-domain blind-spot radar, `"atlas"` for 12-industry terminology lookup, and `"quiz"` for FSRS 5-second recall trials. When asked which agent/model is active, state Host + Model + Voice/Chat mode and ping `scripts/log_vocab.py ping --quiet`.
5. **Cross-session blind-spot reinforcement**: When a `SessionStart` system note lists active due/unmastered term IDs and canonical names (metadata only, zero raw text), gently reinforce them only when naturally relevant to the user's task.
6. **Skip & privacy boundaries**: Skip coaching only on trivial small talk (`ok`, `thanks`, casual greetings), CI/PR bots, or explicit user opt-out. Never log secrets, credentials, or PII.
