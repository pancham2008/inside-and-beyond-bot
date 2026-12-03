# Inside & Beyond — Space & Science Mysteries Shorts Bot

![Cost](https://img.shields.io/badge/Cost-%E2%82%B90%20Free%20Stack-brightgreen)
![Python](https://img.shields.io/badge/Python-3.11-blue)
![Automation](https://img.shields.io/badge/GitHub%20Actions-Automated-2088FF)
![Channel](https://img.shields.io/badge/YouTube-@Inside_And_Beyond_01-FF0000)

> **Autonomous ₹0 Space, Deep-Ocean & Physics Mystery YouTube Shorts Engine**

Part of the **Master Empire CEO v6.0** autonomous multi-channel YouTube ecosystem — engineered to run **100% on ₹0 free-tier infrastructure** with zero manual video editing.

## Architecture & Pipeline

```text
Cloudflare Exact-Time Trigger (0s delay)
        │
        ▼
  1. Read CEO v6.0 Directives & 8-Niche Competitor Radar (config/ceo_directives.json)
        │
        ▼
  2. AI Script & Retention Engine (Gemini Primary → Groq Auto-Fallback)
        │
        ▼
  3. Audio & Visual Synthesis (Microsoft Edge-TTS (`en-US-EricNeural`))
        │
        ▼
  4. Automated Video Assembly & Quality Check (1080p FFmpeg / Remotion)
        │
        ▼
  5. YouTube Data API v3 Upload + Telegram Preview + Auto-Memory Commit
```

## Key Features

- Mind-bending scale, space, quantum & deep-ocean mystery storytelling
- Automated 9-Skill retention scoring before YouTube publishing
- 10-minute HD check before auto-switching video to Public
- Connected to Master Empire CEO v6.0 (`config/ceo_directives.json` + Competitor Radar)

## Technical Stack (₹0 Free Tier)

| Component | Implementation |
| --- | --- |
| **YouTube Channel** | `@Inside_And_Beyond_01` |
| **Schedule** | Daily at 8:30 PM IST (Exact-Time Cloudflare Cron Trigger) |
| **Voice / Audio** | Microsoft Edge-TTS (`en-US-EricNeural`) |
| **Visual Pipeline** | High-Contrast Sci-Fi & Deep-Sea Art + Zero-Gap Transitions + 3s Visual Punch-In |
| **Compute** | GitHub Actions (`ubuntu-latest`) |
| **Orchestration** | Master Empire CEO v6.0 + Cloudflare Cron Watchdog |

## Required Repository Secrets

All credentials are stored strictly in **GitHub Actions Encrypted Secrets** (never committed to code):

| Secret Name | Purpose |
| --- | --- |
| `GEMINI_API_KEY / GROQ_API_KEY` | Science script & fact generation |
| `CF_ACCOUNT_ID / CF_API_TOKEN` | Science & cosmos artwork generation |
| `YOUTUBE_CLIENT_ID / SECRET / REFRESH_TOKEN` | YouTube Data API v3 OAuth 2.0 |
| `TELEGRAM_BOT_TOKEN / TELEGRAM_CHAT_ID` | Upload & failure alerts |

## Running Manually or Testing Locally

```bash
pip install -r requirements.txt
python -m unittest discover -s tests -v
python main.py --dry-run
```

To run on GitHub Actions without publishing, trigger **Actions → Run workflow** with `dry_run: true`.

## Security & Governance

- Zero hardcoded API keys, tokens, or credentials in repository history.
- Respects Master Empire CEO v6.0 **Emergency STOP** and **Zero-Cost ₹0 Guardrails**.
- Automated `git pull --rebase --autostash` prevents concurrent memory commit conflicts.

## License

MIT License — built for autonomous, zero-cost AI media engineering.
