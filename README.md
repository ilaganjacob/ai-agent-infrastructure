# AI Agent Infrastructure

**Try the live bot → [@codepker_bot on Telegram](https://t.me/codepker_bot)**

![Telegram Bot Page](assets/telegram-bot-page.png)

---

## Overview

Self-hosted autonomous AI agent running 24/7 on a Linux VPS with Telegram messaging integration and cron-based task automation. Deployed as a systemd service, the agent persists across reboots and operates independently — no local machine required.

Designed, provisioned, and maintained from scratch — demonstrating cloud infrastructure, AI deployment, messaging API integration, and production monitoring skills.

## Architecture

```
┌─────────────────┐       ┌─────────────────────────────────────┐
│   Telegram       │       │   DigitalOcean VPS (Ubuntu 22.04)  │
│   (iPhone,       │◄─────►│                                     │
│    Laptop)       │       │  ┌───────────────────────────────┐  │
└─────────────────┘       │  │  hermes-gateway.service        │  │
                           │  │  (systemd — 24/7)             │  │
                           │  │                               │  │
                           │  │  ┌─────────────────────────┐  │  │
                           │  │  │  Hermes AI Agent        │  │  │
                           │  │  │  • LLM reasoning        │  │  │
                           │  │  │  • Web search & extract │  │  │
                           │  │  │  • Code execution        │  │  │
                           │  │  │  • File operations       │  │  │
                           │  │  │  • Sub-agent delegation  │  │  │
                           │  │  └─────────────────────────┘  │  │
                           │  │                               │  │
                           │  │  ┌─────────────────────────┐  │  │
                           │  │  │  Cron Scheduler         │  │  │
                           │  │  │  • Recurring jobs       │  │  │
                           │  │  │  • Report delivery      │  │  │
                           │  │  │  • Infrastructure checks│  │  │
                           │  │  └─────────────────────────┘  │  │
                           │  └───────────────────────────────┘  │
                           │                                     │
                           │  ┌───────────────────────────────┐  │
                           │  │  Observations & Logs          │  │
                           │  │  • Session database (SQLite)  │  │
                           │  │  • Task histories             │  │
                           │  │  • Gateway activity logs      │  │
                           │  │  • Skill usage telemetry      │  │
                           │  └───────────────────────────────┘  │
                           └─────────────────────────────────────┘
```

## Features

### 📱 Telegram Bot — 24/7 Access
Message the agent from any device via Telegram. No SSH needed. Works from phone, laptop, or tablet. Uses long-polling for instant message delivery.

**Try it now:** [t.me/codepker_bot](https://t.me/codepker_bot)

### ⚡ Real-time Capabilities
- Web search and page extraction via Firecrawl
- Image generation (FLUX 2, DALL-E, Midjourney proxies)
- Code execution in sandboxed environment
- File read/edit/search across the filesystem
- Sub-agent delegation for parallel tasks

### 🤖 Autonomous Operation
- **Persistent memory** — remembers preferences and context across sessions
- **Self-improving skills** — creates reusable workflows after completing tasks
- **Cross-session recall** — can search past conversations

### ⏰ Scheduled Automation (Cron)
Built-in cron scheduler for recurring tasks, with delivery to Telegram:
- Automated daily reports
- Infrastructure health checks
- Scheduled research or monitoring tasks

## Tech Stack

| Layer | Technology |
|-------|-----------|
| **Hosting** | DigitalOcean VPS (Ubuntu 22.04, 2GB RAM) |
| **Agent Framework** | [Hermes Agent](https://github.com/NousResearch/hermes-agent) (open source) |
| **LLM Provider** | Nous Portal (Claude, GPT, Gemini, DeepSeek, 300+ models) |
| **Messaging** | Telegram Bot API (python-telegram-bot) |
| **Process Management** | systemd (auto-start on boot, auto-restart on failure) |
| **Scheduling** | Built-in cron with Telegram delivery |
| **Web Search** | Firecrawl (via Tool Gateway) |
| **Image Gen** | FAL.ai (via Tool Gateway) |
| **Auth** | OAuth (Nous Portal) |
| **Observability** | Gateway logs, error logs, session databases |

## Gateway Status

```
Loaded: loaded (/etc/systemd/system/hermes-gateway.service; enabled)
Active: active (running)
Platforms: telegram ✓ connected
Memory: ~120MB at rest
```

## Setup Highlights

- **Security-first:** OAuth token-based auth, no long-lived API keys in dotfiles
- **Persistence:** systemd service survives reboots and SSH disconnects
- **Monitoring:** Built-in logging, error diagnostics, crash recovery
- **SSH-only management:** No web dashboard exposed to public internet

## About

Built by [Jacob Ilagan](https://github.com/ilaganjacob) — full-stack developer in Toronto, Canada. This project demonstrates practical infrastructure and AI deployment skills outside of day-job experience.

Message the bot at [t.me/codepker_bot](https://t.me/codepker_bot) to see it in action.
