# ⚡ Will AI Take Your Job? — AI Exposure Calculator

**English | [中文](README.zh.md)**

> LLMs ship a new model every 1.5 days. Type in your job and find out where you stand
> on the AI wave — out front, or safely on shore. Backed by a **774-occupation academic
> dataset**, zero third-party dependencies, with a built-in web UI.

![Python](https://img.shields.io/badge/python-3.8%2B-blue)
![Dependencies](https://img.shields.io/badge/dependencies-0-brightgreen)
![License](https://img.shields.io/badge/license-MIT-yellow)
![Data](https://img.shields.io/badge/data-AIOE%20dataset-orange)

**Why it's worth a look:**

- 🚫 **Zero dependencies** — pure Python standard library + vanilla HTML/CSS/JS. `git clone` and run.
- 📚 **Academic data, not vibes** — uses the **AIOE dataset** (Felten, Raj & Seamans, *Strategic Management Journal*, 2021). No hand-written scores anywhere in the repo.
- 🎯 **Generative-AI specific** — uses the **Language Modeling AIOE** score: how much "what LLMs can do" overlaps with your job.
- 🖥️ **CLI + Web + API**
- 🤚 **Honest** — it measures *exposure*, not a *death sentence*. That caveat is front and center.

---

## 🚀 Quick start

```bash
git clone https://github.com/wei011/ai-replace-calculator.git
cd ai-replace-calculator

# Web UI (recommended)
python3 webapp/server.py --port 8050
# open http://localhost:8050

# CLI
python3 run.py programmer
python3 run.py --rank      # danger board / safe-harbor board

# Rebuild data from the open dataset (optional)
python3 -m src.fetch
```

> Note: the web UI and job names are currently localized in Chinese
> (the searchable list covers 137 common jobs). The methodology, data, and code are language-agnostic.

---

## 🔴 Most exposed vs 🛡️ Safest (real data, excerpt)

| Most exposed to AI | Score | | Safest from AI | Score |
|---|---|---|---|---|
| Telemarketers | 100% | | Dancers | 0.4% |
| Literature professors | 99.9% | | Construction workers | 6.3% |
| History / foreign-language professors | 99% | | Truck drivers | 6.6% |
| Lawyers | 94% | | Welders | 9.0% |
| Translators / interpreters | 90% | | Firefighters | 9.3% |
| **Programmers** | **77%** | | Chefs / barbers | <15% |

One-line summary of the data: **the more a job runs on language, text and knowledge,
the higher its exposure; the more it runs on the body, the hands and being physically
present, the safer it is.** Even programmers land at 77%.

---

## 🧠 How the score works

### Data source: the AIOE dataset (`src/fetch.py`)

[AIOE-Data/AIOE](https://github.com/AIOE-Data/AIOE) maps 10 AI applications onto the
52 occupational abilities defined by O*NET (relatedness from a crowdsourced matrix),
then computes each occupation's exposure as a weighted average. We use the
**Language Modeling AIOE** variant — LLM-specific — covering 774 occupations.

### Metric: the AI exposure index (`src/engine.py`)

Your job's raw exposure is converted to its **percentile** among all 774 occupations —
80% means "more exposed than 80% of jobs." Five tiers:

**🔴 High (80+) → 🟠 Elevated → 🟡 Medium → 🟢 Lower → 🛡️ Safe harbor (<20)**

---

## 🤚 It measures EXPOSURE, not a layoff verdict

This has to be said clearly, or it's just an anxiety machine:

- **High exposure ≠ guaranteed unemployment.** It means your work overlaps a lot with
  what LLMs can do — which could mean *replaced*, or being the **first in line to 10x
  yourself with AI**.
- AIOE captures *ability-level overlap*; it does not model real-world cost, regulation,
  or the trust factors that slow adoption down.
- It's a **map of where the wind is blowing**, not a sentence.

**The right use:** see your exposure, then move your effort toward what AI can't do —
presence, relationships, judgment, accountability, and *directing AI itself*.

---

```
License: MIT  ｜  Dependencies: 0  ｜  Data: AIOE (Felten et al. 2021)  ｜  Run: python3 webapp/server.py
```
