# [🎙️Discord_PRR_Level_Bot](https://github.com/YandLim/PRR-Level-DiscordBot)

Ever wondered how much time you actually spend in voice chat with your friends? PRR Bot tracks every minute you spend together in voice channels, pairs you up using real math, and builds a relationship level system out of it — because your friendship deserves a leaderboard.

---

## ✨ The story behind the project

It started with a simple realization — me and my friends spend *a lot* of time in voice chat together. Like, embarrassingly a lot. But there was no way to actually see that. No proof. No receipts. No bragging rights.

So I thought: what if the Discord bot could track that? Not just hours, but *who* you spend them with. And what if those hours actually meant something — levels, ranks, a whole relationship progression system?

That's how PRR Bot was born. PRR stands for **Pair Relationship Ranking** — a bot that watches who's in voice chat together, calculates pairs using the `n(n-1)/2` formula, gives points every minute, and ranks those pairs by how much time they've put in together. The more you vibe together, the higher your level.

It's part productivity tracker, part friendship monument.

---

## ⚙️ Workflow

![Flowchart](attachment/Discord_prr_bot.png)

---

## 🏆 Level System

| Level | Name | Points Required |
|-------|------|----------------|
| 1 | Solo Queue | 0 pts |
| 2 | Lobby Stranger | 500 pts |
| 3 | Party Member | 1,000 pts |
| 4 | Trusted Ally | 4,000 pts |
| 5 | Cosmic Duo | 10,000 pts |
| 6 | Legendary Bond | 20,000 pts |
| 7 | Get Some Life Guys | 35,000 pts |

---

## 🎮 Point System

Every pair earns **1 point/minute** while in the same voice channel.

**Boost condition — 1.5x points/minute** applies when:
- Only 2 humans in the channel, or
- 2 humans + 1 bot (the third one is probably just a music bot anyway)

Pairs are calculated using `n(n-1)/2`. So if A, B, C, D are in a channel together, that's 6 active pairs: AB, AC, AD, BC, BD, CD — all earning points simultaneously.

---

## 🤖 Commands

| Command | Description | Access |
|---------|-------------|--------|
| `!stats` | Show your pair stats with pagination | Everyone |
| `!leaderboard` | Top 10 pairs ranked by points | Everyone |
| `!levels` | Display the full level list | Everyone |
| `!setchannel` | Set notification channel | Admin only |
| `!help` | Show all commands | Everyone |

---

## ❓ How to run:

1. Clone the repository and install dependencies:

```
uv sync
```

2. Create a `.env` file in the root directory:

```
TOKEN=<YOUR_BOT_TOKEN>

HOST=localhost
USER=<YOUR_DB_USER>
PASS=<YOUR_DB_PASSWORD>
DATABASE=Prr_Discord_Bot
```

3. Invite the bot to your server with the following permissions: `View Channels`, `Connect`, `Read Message History`, `Send Messages`, `Embed Links`.

4. Run the bot:

```
python main.py
```

5. Use `!setchannel` in your desired channel to set where level-up notifications will appear.

---

## 📚 The libraries and framework I work with:

1. **discord.py**
   - Main framework for bot interaction
   - Event listeners for voice state updates
2. **mysql-connector-python**
   - Store and retrieve pair data persistently
   - Handle all database operations
3. **python-dotenv**
   - Secure storage for bot token and DB credentials
   - Keeps sensitive data out of the codebase
4. **asyncio**
   - Background task loop every 1 minute
   - Non-blocking point calculation for all active pairs

---

## 🤷‍♂️ What I Learn

- The `n(n-1)/2` formula is surprisingly elegant for real-world pairing problems
- Background tasks in `discord.py` need careful state management to avoid double-counting
- Structuring a bot with Cogs makes everything cleaner and easier to debug
- A simple idea becomes genuinely fun when you add a progression system to it

