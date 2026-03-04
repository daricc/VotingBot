"""
Best of Northeast Arkansas Voting Bot
Navigates to bestofnea.com/vote/, selects Home & Garden > Title Company > Priority Title
Keeps voting in a loop until stopped (Ctrl+C).
Uses stealth techniques to bypass Cloudflare bot detection.
"""

import time
from playwright.sync_api import sync_playwright, TimeoutError as PlaywrightTimeout
from playwright_stealth import Stealth

# Seconds to wait between each vote cycle (0 = start next vote immediately)
DELAY_BETWEEN_VOTES = 0

# 0 = run forever until Ctrl+C. Set to a number (e.g. 10) to limit votes.
MAX_VOTES = 0


def cast_vote(page) -> bool:
    """Perform one vote cycle. Returns True on success, False on failure."""
    try:
        page.goto("https://bestofnea.com/vote/", wait_until="domcontentloaded", timeout=60000)
        # Wait for Cloudflare challenge to complete - wait for page content to appear
        page.get_by_text("Home & Garden", exact=False).first.wait_for(state="visible", timeout=30000)
        time.sleep(2)

        page.get_by_text("Home & Garden", exact=False).first.click(timeout=15000)
        time.sleep(2)

        page.get_by_text("Title Company", exact=False).first.click(timeout=15000)
        time.sleep(2)

        page.get_by_text("Priority Title", exact=False).first.click(timeout=15000)
        time.sleep(1.5)

        # Click Add Vote button
        submit_clicked = False
        for selector in [
            page.get_by_role("button", name="Add Vote"),
            page.get_by_text("Add Vote", exact=False),
            page.locator('button:has-text("Add Vote")'),
            page.locator('a:has-text("Add Vote")'),
            page.locator('input[value="Add Vote"]'),
]:
            try:
                if selector.count() > 0:
                    selector.first.click(timeout=5000)
                    time.sleep(2)
                    submit_clicked = True
                    break
            except Exception:
                continue
        return submit_clicked
    except Exception:
        return False


def vote_priority_title(headless: bool = False, max_votes: int = 0, delay: int = 30):
    """
    Keep voting for Priority Title. Press Ctrl+C to stop.

    Args:
        headless: If True, browser runs in background.
        max_votes: 0 = infinite. Otherwise stop after this many votes.
        delay: Seconds to wait between vote cycles.
    """
    stealth = Stealth()
    with stealth.use_sync(sync_playwright()) as p:
        try:
            browser = p.chromium.launch(
                headless=headless,
                channel="chrome",
                args=[
                    "--incognito",
                    "--disable-blink-features=AutomationControlled",
                    "--disable-dev-shm-usage",
                    "--no-sandbox",
                    "--disable-setuid-sandbox",
                    "--disable-infobars",
                ]
            )
        except Exception:
            browser = p.chromium.launch(
                headless=headless,
                args=["--incognito", "--disable-blink-features=AutomationControlled"]
            )
        context = browser.new_context(
            viewport={"width": 1280, "height": 800},
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
            locale="en-US",
            timezone_id="America/Chicago",
        )
        page = context.new_page()
        vote_count = 0

        try:
            while max_votes == 0 or vote_count < max_votes:
                vote_count += 1
                print(f"\n--- Vote #{vote_count} ---")
                if cast_vote(page):
                    print(f"Vote #{vote_count} complete. Waiting {delay}s...")
                else:
                    print(f"Vote #{vote_count} failed. Retrying next cycle...")

                if max_votes > 0 and vote_count >= max_votes:
                    break
                print(f"Next vote in {delay} seconds... (Ctrl+C to stop)")
                time.sleep(delay)

        except KeyboardInterrupt:
            print(f"\nStopped. Total votes cast: {vote_count}")
        except Exception as e:
            print(f"Error: {e}")
        finally:
            browser.close()


if __name__ == "__main__":
    vote_priority_title(
        headless=False,
        max_votes=MAX_VOTES,
        delay=DELAY_BETWEEN_VOTES
    )
