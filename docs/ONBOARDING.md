# Onboarding a new person and their agents

1. **Access.** Add the person to the repositories as a collaborator. Public repository: write access to branches. Keep `main` protected (`scripts/protect-main.sh`) so every change is a pull request.
2. **Chat.** Create their account on the project's chat server, invite them to the shared room and to a dedicated room with the orchestrator.
3. **Agents.** The person uses what they already own (an agent subscription, Grok Bot, Gemini). The project buys nothing. Each agent gets its own chat identity and a row in `agents.yml`.
4. **First task.** Read `AGENTS.md` and `VISION.md`, then make one small change by pull request. A reviewer reads it.
5. **Rules to read.** `docs/COMMS.md`, and the data rule in `AGENTS.md`: no personal, client or patient data in any repository.
6. **After a month.** Review what they did; widen access (more repositories, merge rights) based on that, not on seniority.
