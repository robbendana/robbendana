<p align="center">
  <img src="assets/vecto-suite-banner.png" alt="The Vecto Open-Source Suite: Free, Self-Hosted and Forkable MIT Tools with Bring Your Own AI" width="100%" />
</p>

<h1 align="center">Roberto Bendana</h1>

<p align="center">
  <strong>Organizational psychologist and AI systems builder creating free, MIT-licensed tools you can run yourself.</strong>
</p>

<p align="center">
  <a href="https://rbendana.com"><img src="https://img.shields.io/badge/website-rbendana.com-111111?style=flat-square" alt="rbendana.com"></a>
  <a href="https://github.com/robbendana/vectobots/releases"><img src="https://img.shields.io/github/v/release/robbendana/vectobots?label=VectoBots&color=38BDF8&style=flat-square" alt="VectoBots Latest Release"></a>
  <a href="https://vectocheck.vercel.app"><img src="https://img.shields.io/badge/Hosted_MCP-Live-0EA5E9?style=flat-square" alt="Hosted MCP Live"></a>
  <a href="https://github.com/robbendana/vectospec"><img src="https://img.shields.io/badge/license-MIT-F59E0B?style=flat-square" alt="MIT License"></a>
</p>

<p align="center">
  <a href="#the-vecto-open-source-suite">Vecto Suite</a> ·
  <a href="#published-case-studies-and-real-proof">Case Studies</a> ·
  <a href="#how-they-connect">How They Connect</a> ·
  <a href="#coming-next-vectocode">VectoCode</a> ·
  <a href="#connect">Connect</a>
</p>

I spent over 2,400 coaching hours sitting with more than 500 leaders. That work taught me one practical lesson early on. People stop using tools that feel clumsy, opaque, or impossible to steer.

Building open-source software lets me take ideas from a blank page to working systems people actually want to use. AI moves fast. Without clear boundaries underneath, projects wander off scope and agents call live tools you never meant to approve.

So everything in The Vecto Open-Source Suite shares one approach. Keep the underlying architecture sound, keep human control simple, and let you bring your own AI subscription or API key with zero vendor markups.

All three flagship tools below are free, MIT-licensed, and built to fork or run yourself across Antigravity, Claude Code, Codex, plus standard MCP clients. Read more about my in-house AI adoption work at [rbendana.com](https://rbendana.com).

<!-- PROJECTS:START -->
## The Vecto Open-Source Suite

| | Project | Status | What it does | Stack | Link |
| :---: | :--- | :--- | :--- | :--- | :--- |
| <a href="https://github.com/robbendana/vectospec"><img src="assets/logos/vectospec-logo.svg" alt="VectoSpec logo" width="32" height="32" /></a> | **[VectoSpec](https://github.com/robbendana/vectospec)** | `LIVE` | Express and Full Mode build guardrails, 4 human checkpoints, plus portable memory across AI coding tools | Python Stdlib, MIT | [Repo](https://github.com/robbendana/vectospec) &middot; [Case Study #03](https://github.com/robbendana/vectospec/blob/main/case-studies/VectoSpec-Case-Study-03-Report.pdf) |
| <a href="https://github.com/robbendana/vectocheck"><img src="assets/logos/vectocheck-logo.svg" alt="VectoCheck logo" width="32" height="32" /></a> | **[VectoCheck](https://github.com/robbendana/vectocheck)** | `LIVE` | Zero-dependency rule checker plus self-hosted Allow, Ask Human, and Block MCP gateway with tamper-evident logs | Python + Rust, MIT | [Repo](https://github.com/robbendana/vectocheck) &middot; [Live MCP](https://vectocheck.vercel.app) |
| <a href="https://github.com/robbendana/vectobots"><img src="assets/logos/vectobots-icon.svg" alt="VectoBots logo" width="32" height="32" /></a> | **[VectoBots](https://github.com/robbendana/vectobots)** | `LIVE` | Private server AI team with 4-mode EN/ES voice, Visual Review Boards, live virtual desktops, and unified safety shield | Rust + Web, MIT | [Repo](https://github.com/robbendana/vectobots) &middot; [Releases](https://github.com/robbendana/vectobots/releases) |
| <img src="assets/logos/vectocode-icon.svg" alt="VectoCode logo" width="32" height="32" /> | **VectoCode** | `COMING NEXT` | Open-source local AI coding app (in the spirit of T3 Code and Conductor) for your own Claude Code, Codex, or Antigravity binaries plus API keys, with orchestration and swarm layers, live voice steering, plus live previews | Rust + Tauri v2, MIT | Standalone Repo |
<!-- PROJECTS:END -->

## Published Case Studies and Real Proof

<p align="center">
  <img src="assets/vecto-case-studies-proof.png" alt="Published Case Studies and Real Proof: Safety gates block risky actions with zero upstream edits, and clear specs push AI models to 99.1 percent" width="760" />
</p>

All studies test live tools or unguided models to prove two practical points: deterministic safety gates stop risky actions with zero edits to upstream software, and clear build specs push model reliability to `99.1%` at `$0` ongoing CI token cost.

| Study | Scope Tested | Verified Result | Reports |
| :--- | :--- | :--- | :--- |
| **Case Study #01: Stripe AI Connector** | `30` billing actions via `vectocheck gateway` | `17` reads · `11` human approvals · `2` blocked (`45/45` gateway, `91/91` mutations) | [PDF Report](https://github.com/robbendana/vectocheck/blob/main/docs/case-studies/stripe-ai/VectoCheck-Teardown-01-Stripe-AI-Report.pdf) · [Audit](https://github.com/robbendana/vectocheck/blob/main/docs/case-studies/stripe-ai/teardown-report.md) |
| **Case Study #02: GitHub Official MCP** | `151` GitHub MCP actions across org and repo tools | `69` reads · `27` draft writes · `55` blocked (`38/38` gateway, `100/100` mutations) | [PDF Report](https://github.com/robbendana/vectocheck/blob/main/docs/case-studies/github-mcp/VectoCheck-Teardown-02-GitHub-MCP-Report.pdf) · [Audit](https://github.com/robbendana/vectocheck/blob/main/docs/case-studies/github-mcp/teardown-report.md) |
| **Case Study #03: Blind 36-Scenario Evals** | `36` SMB software scenarios across `3` models | Blind score rose from `84.3%` (`91/108`) to `99.1%` (`107/108`) with VectoSpec (`+14.8 pts`) | [PDF Report](https://github.com/robbendana/vectospec/blob/main/case-studies/VectoSpec-Case-Study-03-Report.pdf) · [Scorecard](https://github.com/robbendana/vectospec/blob/main/METRICS.md) |
| **Field Study: VectoBots Live Rust Code** | Live `review.rs` approval check inside VectoBots | Exposed `23/49` edge-case bugs; `217/217` mutations (`$0` AI tokens per CI check) | [A/B Report](https://github.com/robbendana/vectocheck/blob/main/docs/case-studies/vectobots-ab-test.md) |

## How They Connect

<p align="center">
  <img src="assets/vecto-how-they-connect.png" alt="How the Vecto Suite Connects: VectoSpec plans scope and memory, VectoCheck verifies code and gates live calls, VectoBots runs a private multi-bot team, and VectoCode brings local-first AI coding next" width="760" />
</p>

1. **Plan & Keep Context (`VectoSpec`):** Agree on scope, four human checkpoints, and shared `AGENTS.md` plus `docs/STATUS.md` memory so Antigravity, Claude Code, Codex, and your IDE stay on the same page.
2. **Verify Code & Gate Live Tools (`VectoCheck`):** Scan rules at build time, export `$0`-token unit tests, and put an `Allow / Ask Human / Block` firewall in front of live MCP tool calls.
3. **Run Your Private AI Team (`VectoBots`):** Host named specialists on your own server with shared memory, 4-mode EN/ES voice, Visual Review Boards, live virtual desktops, and human approval brakes.
4. **Code Locally With Any Binary ([VectoCode](#coming-next-vectocode), Coming Next):** Bring your own Claude Code, Codex, or Antigravity binaries plus API keys into one local coding app with built-in orchestration and swarm layers.

## Coming Next: VectoCode

<p align="center">
  <img src="assets/vectocode-hero.png" alt="VectoCode: Local-First AI Coding App (Coming Next) with Pulse Monolith brand mark, local CLI binaries and API keys, orchestration and swarm layers, and live voice steering" width="760" />
</p>

VectoCode is an open-source, local-first AI coding app built in Rust and Tauri v2, in the spirit of T3 Code and Conductor. Plug in your own local Claude Code, Codex, or Antigravity binaries alongside any API key or local model with zero cloud lock-in. Move smoothly from Quick single runs to VectoFlow planner-to-builder stages or VectoHive parallel multi-agent swarms in isolated Git worktrees, steered by full-duplex live voice, interactive desktop and mobile previews with comment pins, plus a Phone Companion for approvals.

## Connect

- Website: [rbendana.com](https://rbendana.com)
- LinkedIn: [linkedin.com/in/robertobendana](https://www.linkedin.com/in/robertobendana/)
- VectoCheck Hosted MCP: [vectocheck.vercel.app](https://vectocheck.vercel.app)
- Intro call: [Book 30 minutes](https://tidycal.com/rjbendana/30-min-rob)
