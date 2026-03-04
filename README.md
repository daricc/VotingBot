# Best of NEA Voting Bot

Automates voting on https://bestofnea.com/vote/ for:
- **Category:** Home & Garden
- **Subcategory:** Title Company  
- **Business:** Priority Title

## Setup

1. **Install Python** (3.9+) if you don't have it.
2. **Install Google Chrome** – the bot uses Chrome (not Chromium) for better Cloudflare bypass.
3. **Install dependencies:**
   ```bash
   cd VotingBot
   pip install -r requirements.txt
   python -m playwright install
   ```

4. **Run the bot:**
   ```bash
   python bestofnea_vote_bot.py
   ```

## Usage

- The bot **keeps voting in a loop** until you press **Ctrl+C** to stop.
- Delay between votes: edit `DELAY_BETWEEN_VOTES` (default 30 seconds) in the script.
- To limit how many votes: set `MAX_VOTES = 10` (or any number). Use `0` for unlimited.
- To run in the background (no visible browser), set `headless=True` in the script.

## Note

If the website structure changes, you may need to adjust the selectors in `bestofnea_vote_bot.py`. Run with `headless=False` first to watch the automation and debug any issues.
