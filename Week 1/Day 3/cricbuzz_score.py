
from playwright.sync_api import sync_playwright, TimeoutError

URL = "https://www.cricbuzz.com/"
TEAM_1 = r"span.text-cbTxtPrim.dark\:text-cbWhite.block.wb\:hidden.truncate.max-w-full"
TEAM_2 = r"span.text-cbTxtSec.dark\:text-cbTxtSec.block.wb\:hidden.truncate.max-w-full"
SCORE_SELECTOR_1 = r"span.font-medium.wb\:font-semibold.text-cbTxtPrim.dark\:text-cbWhite.w-1\/2.truncate"
SCORE_SELECTOR_2 = r"span.font-medium.wb\:font-semibold.text-cbTxtSec.dark\:text-cbTxtSec.w-1\/2.truncate"
MATCH_RESULT = "span.text-cbComplete"

with sync_playwright() as p:

    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    try:
        print("Opening Cricbuzz...")

        page.goto(URL, wait_until="domcontentloaded", timeout=60000)

        # Wait for the actual score element
        page.locator(SCORE_SELECTOR_1).first.wait_for(
            state="visible",
            timeout=20000
        )

        teamA = page.locator(TEAM_1).first.inner_text()

        # Wait for the actual score element
        page.locator(SCORE_SELECTOR_1).first.wait_for(
            state="visible",
            timeout=20000
        )

        teamB = page.locator(TEAM_2).first.inner_text()


        # Wait for the actual score element
        page.locator(SCORE_SELECTOR_1).first.wait_for(
            state="visible",
            timeout=20000
        )

        # Extract score
        score = page.locator(SCORE_SELECTOR_1).first.inner_text()

        page.locator(SCORE_SELECTOR_2).first.wait_for(
            state="visible",
            timeout=20000
        )
        score2 = page.locator(SCORE_SELECTOR_2).first.inner_text()

        page.locator(MATCH_RESULT).first.wait_for(
            state="visible",
            timeout=20000
        )

        result = page.locator(MATCH_RESULT).first.inner_text()

        print("\n===== CRICBUZZ LIVE SCORE =====")

        print(teamA ,"VS", teamB)
        print(score)
        print(score2)
        print("\n",result)

        teamA_element = page.locator(TEAM_1).filter(has_text=teamA).first

        match_card = teamA_element.locator(
            "xpath=ancestor::a[1]"
        )

        print("Match link:", match_card.get_attribute("href"))

        # Click the match
        match_card.click()

        print("Match opened:", page.url)

    except TimeoutError:
        print("\nNo visible live score found.")
        print("There may be no live match or the selector may need checking.")

    except Exception as e:
        print(f"\nError: {e}")

    finally:
        page.screenshot(path="score.png", full_page=True)
        print("\nScreenshot saved: score.png")

        browser.close()
