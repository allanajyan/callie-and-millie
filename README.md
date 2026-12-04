# Callie & Millie

Two cats, one shared Python codebase. Callie maintains order; Millie causes controlled chaos.

**Status: v0.1.0-alpha starter source. Not yet live-tested against Discord.**

## Features
Callie: staff-gated warn, timeout, kick, ban, history, log channel, exact staff-written announcements, welcome/goodbye, opt-in repeated-message spam filtering and optional Gemini replies.
Millie: configurable idle messages, silence, meow, feed, pet, shared care totals, rock-paper-scissors and optional Gemini replies. Idle messages use a four-hour minimum gap per configured channel and a random chance. They never ping members.
Both can operate independently. SQLite settings are scoped by server ID. Run one process per database.

## Setup (Python 3.12 recommended)
1. Create two applications at https://discord.com/developers/applications and create bot tokens.
2. Enable Message Content intent for both and Server Members intent for Callie. Discord approval may be required for larger bots.
3. Install each bot in your test server with bot and applications.commands scopes. Give Callie only needed permissions (view/send/read history, manage messages, moderate members, kick/ban members); Millie needs view/send/read history. Place Callie's role above members she should moderate. Do not give either Administrator.
4. Create a virtual environment and install requirements:
   ```sh
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   cp .env.example .env
   ```
5. Edit .env locally. Never commit tokens. Optional TEST_GUILD_ID registers commands in one test server; remove it for global registration. Optional GEMINI_API_KEY enables provider access only after server staff opt in using /callie ai or /millie ai.
6. Run `python main.py`. Either token may be omitted to run just one bot.

Configure /callie logs, /callie welcome, /callie spamfilter and /millie inactivity in Discord. Use /millie silence to stop idle messages.

AI prompts are sent to Google Gemini when opted in. Only explicitly supplied questions or messages mentioning the bot are sent; no channel history is sent. Inform members before enabling. AI replies cannot invoke moderation commands. Logs store IDs, actions and reasons locally; restrict access to the database and log channel. Use a test server first.

## Roadmap
Tickets, role selection, link filters, deleted/edited message logs, scheduled reminders, announcement drafts, XP, treat economy, polls, giveaways, quiet hours, richer cat moods, integrations and music are not implemented yet.

## Deployment
Run on an always-on Python host. Persist the data directory. The source is public; your runtime credentials and data must remain private.

## Credits
Callie — Chief Moderation Officer.
Millie — Chief Mischief Officer.
