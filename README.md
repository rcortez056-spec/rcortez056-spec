<!-- NEWYEAR:START -->
<h2 align="center">🎆 Happy New Year 2027 🎆</h2>
<!-- NEWYEAR:END -->

<!-- FLAGSHIP:START -->
## ⬡ Flagship: guarded-agent-runner

**Run AI agents through a duplicate guard, a loop watchdog and a tamper-evident ledger.**
An action never runs twice, a stuck hand-off loop is stopped, and every step goes into a hash-chained log that shows if anyone edits it.

**[▶ Live demo](https://rcortez056-spec.github.io/guarded-agent-runner/)** · **[Source](https://github.com/rcortez056-spec/guarded-agent-runner)**

Python and CLI, no dependencies, 38 tests, CI on 3.11 to 3.13. The demo page runs the same logic in JavaScript with scripted agents, and a test checks that both versions write identical ledgers. Honest limits are in the README.

Built from three of my earlier tools:<br>
[![sentinel_guard_engine](https://img.shields.io/badge/sentinel__guard__engine-24292f?style=for-the-badge&logo=github&logoColor=white)](https://github.com/rcortez056-spec/sentinel_guard_engine) [![agent-action-ledger](https://img.shields.io/badge/agent--action--ledger-24292f?style=for-the-badge&logo=github&logoColor=white)](https://github.com/rcortez056-spec/agent-action-ledger) [![handoff-watchdog](https://img.shields.io/badge/handoff--watchdog-24292f?style=for-the-badge&logo=github&logoColor=white)](https://github.com/rcortez056-spec/handoff-watchdog)

And a companion for repeated prompts, a cache that refuses wrong matches:<br>
[![similar-prompt-cache](https://img.shields.io/badge/similar--prompt--cache-24292f?style=for-the-badge&logo=github&logoColor=white)](https://github.com/rcortez056-spec/similar-prompt-cache)
<!-- FLAGSHIP:END -->

<!-- CRASHPROOF:START -->
## ⬡ Also new: crashproof-agent

**One agent loop that keeps going when the model misbehaves.**
It repairs broken JSON, retries a flaky model, shrinks long histories, runs each side effect once and stops loops, and logs every step in a hash-chained ledger.

**[▶ Live replay](https://rcortez056-spec.github.io/crashproof-agent/)** · **[Source](https://github.com/rcortez056-spec/crashproof-agent)**

Python and CLI, standard library only, 61 tests, CI on 3.11 to 3.13. The replay page shows eight recorded runs; it does not execute the agent. Tested only with scripted models, and the README says so.

Wires together five of my tools:<br>
[![json-repair](https://img.shields.io/badge/json--repair-24292f?style=for-the-badge&logo=github&logoColor=white)](https://github.com/rcortez056-spec/json-repair) [![context-compactor](https://img.shields.io/badge/context--compactor-24292f?style=for-the-badge&logo=github&logoColor=white)](https://github.com/rcortez056-spec/context-compactor) [![similar-prompt-cache](https://img.shields.io/badge/similar--prompt--cache-24292f?style=for-the-badge&logo=github&logoColor=white)](https://github.com/rcortez056-spec/similar-prompt-cache) [![guarded-agent-runner](https://img.shields.io/badge/guarded--agent--runner-24292f?style=for-the-badge&logo=github&logoColor=white)](https://github.com/rcortez056-spec/guarded-agent-runner) [![handoff-watchdog](https://img.shields.io/badge/handoff--watchdog-24292f?style=for-the-badge&logo=github&logoColor=white)](https://github.com/rcortez056-spec/handoff-watchdog)
<!-- CRASHPROOF:END -->

## Deterministic Guardrail Enforcement

**Schema Validation · Credential Scanning · State Machine Routing**
> Built for enterprise environments where failure is not an option.

![Deterministic Guardrail Enforcement](https://github.com/rcortez056-spec/spec-assets/blob/79c8b235db81d9fb33ed418913ea4781604b252f/Screenshot_10-11-2026_184710_gemini.google.com.jpeg)

---

# Ramon Cortez · AI Systems Architect

[![Devpost](https://img.shields.io/badge/Devpost-003e54?style=for-the-badge&logo=devpost&logoColor=white)](https://devpost.com/rcortez056-spec) [![DoraHacks](https://img.shields.io/badge/DoraHacks-Builder-ff6b35?style=for-the-badge&logo=hackthebox&logoColor=white)](https://dorahacks.io/builder/rcortez056-spec) [![Store](https://img.shields.io/badge/Store-d63a3a?style=for-the-badge&logo=google-chrome&logoColor=white)](https://store.ramoncortezai.com) [![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/ramon-cortez-a227a2112)

<a href="https://lounge.ai/@rcortez056"><img src="https://lounge.ai/api/badge/rcortez056" alt="Ramon Cortez on AI Lounge" height="28"></a>
<a href="https://lnkd.in/p/eZvBV6ZV"><img src="https://img.shields.io/badge/agent--os--mcp-0a66c2?style=for-the-badge&logo=linkedin&logoColor=white" alt="agent-os-mcp"></a> <a href="https://lnkd.in/p/eZz8xmGp"><img src="https://img.shields.io/badge/outbound--sdr--agent-0a66c2?style=for-the-badge&logo=linkedin&logoColor=white" alt="outbound-sdr-agent"></a>

<p align="center">
  <sub>60 agents built &nbsp;·&nbsp; 46 live demos &nbsp;·&nbsp; 13+ production pipelines &nbsp;·&nbsp; 235+ certifications</sub>
</p>

---

## ⬡ Live Demos

### 🔗 [ramoncortezai-demos.vercel.app](https://ramoncortezai-demos.vercel.app)

**[UNIT-01 — Agent Face](https://ramoncortezai-demos.vercel.app/agent-face.html)**
Interactive wireframe mesh AI face. Cursor-tracking pupils, animated circuit traces, state machine (IDLE / THINKING / ALERT). Pure SVG — zero frameworks.

---

Four autonomous AI systems — live in your browser, no setup required.

**[ARS — Autonomous Reasoning System](https://ramoncortezai-demos.vercel.app/ars-demo.html)**
AI reasons step-by-step: Domain Age → DKIM → SPF → Payload Analysis → Confidence Score. Autonomous **BLOCK / QUARANTINE / CLEAR** verdicts with full explainability and a simulated reasoning ledger.

**[Avengers SOC — Security Ops Dashboard](https://ramoncortezai-demos.vercel.app/avengers-soc.html)**
Three AI systems unified — Email Threat Detector, Sentinel Guard Engine, and Tamper-Evident State Ledger — running live every 2.5 seconds.

**[GitBridge AI — Natural Language GitHub Interface](https://ramoncortezai-demos.vercel.app/gitbridge-demo.html)**
Talk to your repo in plain English. Ask about commits, diffs, branches, and open issues — the agent parses intent, routes the query, and shows the action log live. Zero setup, works instantly.

**[Airlock — Egress & API Action Firewall](https://github.com/rcortez056-spec/airlock)**
Intercepts every outbound API call an AI agent attempts to make — scoring it against a threat rules engine before it fires. BLOCK / QUARANTINE / ALLOW verdicts logged to a tamper-evident, append-only SHA-256 hash-chained ledger. Zero dependencies.

> Built with zero frameworks, zero backends. The reasoning chain IS the UI.

# 📊 GitHub Stats:
<table>
<tr>
<td valign="top">

![](https://streak-stats.demolab.com/?user=rcortez056-spec&theme=radical&hide_border=true&ring=00e5ff&fire=ff2d78&currStreakLabel=b8ff00)
</td>
<td valign="middle">

**This month**<br/>
One new open-source tool a day through Dec 31.<br/>
Each one has tests, CI, and an Honest limits section.

</td>
</tr>
</table>

<table>
<tr>
<td valign="middle">

<img src="https://raw.githubusercontent.com/rcortez056-spec/rcortez056-spec/main/language-stack.svg" alt="Most used languages across public repos" width="400">

</td>
<td valign="middle">

**Built this month**

<!-- BUILT:START -->
- [guarded-agent-runner](https://github.com/rcortez056-spec/guarded-agent-runner): Run AI agents through a duplicate guard
- [handoff-watchdog](https://github.com/rcortez056-spec/handoff-watchdog): Find handoff loops, repeated messages and deadlocks in a multi-agent trace
- [context-compactor](https://github.com/rcortez056-spec/context-compactor): Shrink a long AI chat history to a token budget, and check which facts survived
- [agent-reliability](https://github.com/rcortez056-spec/agent-reliability): Pre-deploy gate for AI agent repos
- [mcp-config-audit](https://github.com/rcortez056-spec/mcp-config-audit): Static audit of MCP server config files
- [prompt-clash](https://github.com/rcortez056-spec/prompt-clash): Find instructions that contradict each other inside an AI agent's system prompt
- [red-team-harness](https://github.com/rcortez056-spec/red-team-harness): Attack your own AI agent and see what breaks
- [agent-action-ledger](https://github.com/rcortez056-spec/agent-action-ledger): Tamper-evident log of what AI agents did
<!-- BUILT:END -->

</td>
</tr>
</table>


<!-- Proudly created with GPRM ( https://gprm.itsvg.in ) -->


---

Production-grade agentic workflows, autonomous backend pipelines, and low-code system design engineered for scalable business operations.

## 🔗 Direct Access & Proof-of-Work

* **Client Portfolio & Services:** [View Contra Profile](https://ramoncortezzsa1ogcv.contra.com/)
  
   [Restaurant & Event Catering Qualification Knowledge Base](https://userdata-bcbe5a.stack.tryrelevance.com/files/knowledge_set/4739e460-d5a5-4f1e-accc-ed10229b2ee0/restaurant_event_catering_qualification_knowledge_base_pdf/fdba54c5-dbd7-48dd-a6ac-be7867212ff6.pdf)
  
   [Inbound Lead Intake & Pricing Overview](https://docs.google.com/document/d/1bD-prqBOzq6VzCnMCnljNNjOpHvaaoIkyyM-T82qE2Q/edit?usp=sharing)
  
   [Inbound Lead Intake Form](https://docs.google.com/forms/d/e/1FAIpQLSee448enA43SlQ0x22YFUDYZyGaLUAMy7K5s82YBLWT9NvP4Q/viewform?usp=header)
       
   [Access Full Client Package & Scope Guide](https://docs.google.com/document/d/1W3kjragvEpsg12eQYstqhjrljtsLWjqaclg2ety8eFY/edit?tab=t.0#heading=h.do45k9b144gm)
  > ⚠️ **Calendar is for prospective clients only.** Business owners looking to implement AI automation only — not for networking or general Q&A.

## ⚡ GitBridge AI
> *"Talk to your repo like it's a teammate."*

- **Objective:** Eliminate the gap between natural language intent and GitHub execution.
- **Mechanism:** Conversational agent layer that reads live repo state, synthesizes commit history, and triggers automated workflows — no terminal required.
- **Result:** Developers query, review, and act on their codebase through dialogue alone.

  🟢 **Yes, it's real.** GitBridge AI is a live Node.js webhook server. To use it:
1. Deploy the server to Railway, Render, or any Node.js host
2. Connect your GitHub repo via webhook settings
3. Add your API keys, and it runs in real time

[**📦 See the repo and setup steps →**](https://github.com/rcortez056-spec/gitbridge-ai#getting-started)

---

*Focused purely on architectural system design and proof-of-work.*
[Toggle Wars Agent](https://github.com/rcortez056-spec/toggle-wars-agent)

---

Join me on AI Lounge, the AI founder community · lounge.ai/r/@rcortez056 (invite code RCORTEZ056)
