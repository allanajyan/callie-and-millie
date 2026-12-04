<div align="center">

# 🐾 Callie & Millie

**Two cats. One codebase. Entirely different priorities.**

An aristocratic Discord moderator and a mischievous community companion, inspired by the developer's real-life cats.

![Status](https://img.shields.io/badge/status-v0.1.0--alpha-orange)
![Python](https://img.shields.io/badge/Python-3.12%20recommended-3776AB)
![Discord](https://img.shields.io/badge/discord.py-2.x-5865F2)
![Database](https://img.shields.io/badge/database-SQLite-003B57)

[Meet the cats](#meet-the-cats) · [Command guide](#command-guide) · [Installation](#installation) · [Troubleshooting](#troubleshooting) · [Roadmap](#roadmap)

</div>

> **Early development:** This is an alpha self-hosted project. The features below are implemented in source, but end-to-end Discord testing is still in progress. There is no official hosted public invite service yet.

## Meet the cats

Callie and Millie are not just fictional mascots. They are the beloved real-life pets of the developer behind this project. The idea was to give them their own little corner of the internet, complete with distinct personalities and responsibilities.

### 👑 Lady Callie — Chief Moderation Officer

*“Kindly conduct yourself with dignity, darling.”*

Callie is imagined as an aristocratic feline who runs her Discord server like a respectable establishment. She keeps the peace, welcomes guests, maintains records, and delivers formal warnings with a touch of feline superiority.

### 🐈 Millie — Chief Mischief Officer

*“I have committed a crime. Don't tell Callie.”*

Millie is the playful counterpart: a curious, attention-seeking little cat who loves treats, games and interrupting suspiciously quiet conversations. She is here to make the community feel alive, one meow at a time.

These bot personas are playful interpretations of the developer's pets, not claims about their actual behavior.

## What can they do?

| Feature | Callie | Millie |
| --- | --- | --- |
| Moderation and case history | ✅ | — |
| Repeated-message spam filtering | ✅ | — |
| Welcome and farewell messages | ✅ | — |
| Staff-written announcements | ✅ | — |
| Random messages in quiet channels | — | ✅ |
| Feeding, petting and shared care counters | — | ✅ |
| Rock-paper-scissors | — | ✅ |
| Optional Gemini AI conversations | ✅ | ✅ |
| Independent installation | ✅ | ✅ |

Both bots share a Python codebase and SQLite storage, but each has its own Discord application and token. Server settings are separated by guild ID. You can run either cat alone or both together.

## Command guide

Type `/callie` or `/millie` in a Discord server where the corresponding bot is installed and running. Discord will display the available options.

### 👑 Callie — moderation and management

| Command | Options | What it does |
| --- | --- | --- |
| `/callie warn` | member, reason | Records a formal warning in the moderation history. |
| `/callie timeout` | member, minutes, reason | Times out a member for 1–40,320 minutes. |
| `/callie kick` | member, reason | Removes a member from the server. |
| `/callie ban` | member, reason | Bans a member without deleting their message history. |
| `/callie history` | member | Privately shows up to ten recent moderation cases. |
| `/callie logs` | channel | Selects the moderation case log channel. |
| `/callie announce` | channel, message | Publishes the exact staff-written announcement. |
| `/callie welcome` | channel | Sets the channel for welcome and farewell messages. |
| `/callie spamfilter` | enabled | Toggles basic repeated-message spam deletion. |
| `/callie ai` | enabled | Enables or disables AI replies in the server. |
| `/callie ask` | question | Asks Callie an AI-powered question. |

Moderation commands check staff permissions and role hierarchy. Warnings are recorded, not automatically sent to the warned member. The current log system records Callie's moderation cases, not every server audit event. The spam filter removes repeated identical messages; it is not a general link filter or raid protection system.

**First-time server setup**

1. Run `/callie logs` and choose a private staff channel.
2. Run `/callie welcome` and choose your welcome channel.
3. Run `/callie spamfilter enabled:True` if you want basic spam filtering.
4. Test announcements in a dedicated test channel before using them publicly.

### 🐈 Millie — entertainment and companionship

| Command | Options | What it does |
| --- | --- | --- |
| `/millie meow` | — | Sends a random playful cat message. |
| `/millie feed` | — | Gives Millie a treat and increases the server's treat counter. |
| `/millie pet` | — | Pets Millie and increases the server's pet counter. |
| `/millie status` | — | Displays shared treat and pet totals. |
| `/millie play` | rock, paper or scissors | Plays rock-paper-scissors with Millie. |
| `/millie ask` | question | Starts an optional AI-powered conversation. |
| `/millie inactivity` | channel, minutes | Configures idle messages in one text channel. |
| `/millie silence` | — | Turns off automatic idle messages. |
| `/millie ai` | enabled | Enables or disables AI replies. |

The inactivity, silence and AI configuration commands require Manage Server permission. Feed and pet interactions have per-user cooldowns.

**Try these first**

- `/millie meow` — say hello.
- `/millie feed` — offer a treat.
- `/millie pet` — because obviously.
- `/millie play` — challenge her to a game.

### Millie's idle-channel antics

Server managers can run `/millie inactivity channel:#general minutes:60` (choose your actual channel using Discord's command picker).

Millie checks the configured channel every ten minutes. Once the channel has been quiet for the selected duration, she may randomly post a message, subject to a minimum four-hour gap between her automatic posts. Configuration also starts this cooldown, so do not expect an immediate message. The inactivity setting accepts 30–1,440 minutes, with 120 minutes as the default.

Some of her existing messages:

> meow? is anyone alive?
>
> *Millie is poking you. Repeatedly.*
>
> I am hungry. This is an emergency.
>
> *Millie sits on your keyboard.* asdfghjkl
>
> I brought you a sock. No questions.

Use `/millie silence` whenever the channel needs a break. Automatic messages do not ping members.

## Installation

### 1. Create your Discord applications

Visit the [Discord Developer Portal](https://discord.com/developers/applications). Create separate applications for Callie and Millie (or just the cat you want to run).

In each application's **Bot** settings, enable these gateway intents and save the changes:

| Privileged intent | Callie | Millie |
| --- | --- | --- |
| Message Content | On | On |
| Server Members | On | Off |
| Presence | Off | Off |

Larger applications may need Discord approval for privileged intents.

Generate and securely save each bot token. Never share a token or use the application ID in place of a token.

### 2. Invite the cats to a server

In each application's **Installation** settings, enable Guild Install, select a Discord-provided install link and add the `bot` and `applications.commands` scopes.

| Permissions | Callie | Millie |
| --- | --- | --- |
| View Channels | ✅ | ✅ |
| Send Messages | ✅ | ✅ |
| Read Message History | ✅ | ✅ |
| Manage Messages | ✅ | — |
| Moderate Members | ✅ | — |
| Kick Members | ✅ | — |
| Ban Members | ✅ | — |

Copy the installation link, open it in your browser, select your test server and authorize the bot. Do not grant Administrator permission. Place Callie's role above the members she needs to moderate, and restrict her log channel to authorized staff.

### 3. Download and install

You will need Git, Python (3.12 recommended) and a Discord server you can manage.

```bash
git clone https://github.com/allanajyan/callie-and-millie.git
cd callie-and-millie
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp -n .env.example .env
```

On Windows PowerShell, activate with ` .\.venv\Scripts\Activate.ps1` and copy the example with `Copy-Item .env.example .env` only if .env does not already exist.

### 4. Configure your local environment

On macOS, run `open -e .env` to edit the file in TextEdit. On other platforms use a plain-text editor.

```dotenv
CALLIE_TOKEN=
MILLIE_TOKEN=
DATABASE_PATH=data/cats.sqlite3
GEMINI_API_KEY=
GEMINI_MODEL=gemini-2.5-flash
TEST_GUILD_ID=
```

| Variable | Purpose |
| --- | --- |
| CALLIE_TOKEN | Private token for Callie; leave blank to run only Millie. |
| MILLIE_TOKEN | Private token for Millie; leave blank to run only Callie. |
| DATABASE_PATH | Local SQLite database path. |
| GEMINI_API_KEY | Optional AI provider credential. |
| GEMINI_MODEL | Configurable Gemini model identifier. |
| TEST_GUILD_ID | Optional server ID for test-server command registration. Leave blank for global registration. |

To copy your server ID, enable Developer Mode in Discord's Advanced user settings and right-click the server icon.

Save your file and verify that your tokens are present without printing them:

```bash
python -c 'from dotenv import dotenv_values; c=dotenv_values(".env"); print("Callie:", bool(c.get("CALLIE_TOKEN"))); print("Millie:", bool(c.get("MILLIE_TOKEN")))'
```

### 5. Start the bots

```bash
python main.py
```

Keep the process running. The bots should connect to Discord and register their slash commands. Test with `/millie meow` or configure `/callie logs`.

Press Ctrl+C to stop. For continuous availability, deploy to an always-on Python host with persistent private storage. Run one process per database.

## Optional AI conversations

The cats' core features do not require an AI subscription or API key.

To enable AI, add a valid Gemini API key to your private .env file, restart the service, then run `/callie ai enabled:True` or `/millie ai enabled:True` as a server manager.

Members can use the corresponding ask command or mention the bot with a question. Callie responds in refined, aristocratic language; Millie responds playfully.

AI is disabled by default. When enabled, submitted questions and messages mentioning the bot are sent to Google Gemini. Channel history is not sent. Inform members before enabling it. AI responses cannot execute moderation commands. Provider usage limits and charges may apply; the current build has a short per-server cooldown but no daily budget cap.

## Troubleshooting

| Problem | What to check |
| --- | --- |
| Set CALLIE_TOKEN or MILLIE_TOKEN in .env | Save a valid token in the local .env file; make sure you are in the repository directory. |
| PrivilegedIntentsRequired | Enable the exact required gateway intents in the Developer Portal for each bot and save. Restart the process. |
| Application did not respond | Check that the Python process is still running and review its errors. Verify channel access. |
| Slash commands are missing | Check the installation scopes, TEST_GUILD_ID and command registration. Global updates may take time. |
| Moderation action fails | Check the bot's permissions, your staff permissions and role hierarchy. |
| Millie is not posting | Check the selected channel, inactivity threshold, posting cooldown and history permissions. Posting is randomized. |
| PyNaCl or davey warning | Voice support is not installed and is not required for current text commands. |

## Privacy & security

- Never commit .env files, Discord tokens, AI keys, private logs or user databases. The repository includes ignore rules and a credential-free environment template.
- Use least-privilege bot roles and restrict access to moderation logs.
- Moderation case records contain member IDs, moderator IDs, actions, reasons and timestamps. Server operators are responsible for protecting, retaining and deleting their local data appropriately.
- Rotate any accidentally exposed credentials immediately.
- See [SECURITY.md](SECURITY.md) for security reporting guidance. This alpha is not security-audited.

## Roadmap

| Callie — the court | Millie — the playground |
| --- | --- |
| Support tickets and transcripts | XP, ranks and leaderboards |
| Reaction roles and onboarding improvements | Treat currency, shop and collectibles |
| Link filtering and advanced moderation logs | Hunger, happiness and richer cat moods |
| Scheduled reminders and announcements | Trivia, polls and giveaways |
| AI-assisted announcement drafts and summaries | More games and interactive cat actions |
| External platform notifications | Quiet hours and configurable random events |
| Administration dashboard | Music and optional interactions with Callie |

These are planned features, not currently available commands.

## Contributing

Feedback and bug reports are welcome through [GitHub Issues](https://github.com/allanajyan/callie-and-millie/issues). Please remove private server information and credentials from reports.

An initial storage isolation test is included:

```bash
python -m unittest discover -s tests
```

See [CHANGELOG.md](CHANGELOG.md) for development history. The source is publicly visible; no open-source license has been added yet.

## Credits

Created by [thegeeklygal](https://github.com/allanajyan), inspired by her beloved cats.

- **Callie:** Chief Moderation Officer and distinguished lady of the court.
- **Millie:** Chief Mischief Officer and self-appointed inspector of snacks.

<div align="center">

Made with curiosity, coffee, cat hair, and questionable amounts of feline supervision.

**Callie maintains order. Millie causes controlled chaos.**

</div>
