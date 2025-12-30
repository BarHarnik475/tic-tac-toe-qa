from playwright.sync_api import sync_playwright, expect
from tests.helpers import open_app, set_player_name, board_first_cell, error_caption

def test_cannot_play_without_both_names():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        open_app(page)

        expect(error_caption(page)).to_be_visible()
        expect(board_first_cell(page)).to_be_disabled()

        browser.close()

def test_cannot_use_same_name_for_both_players():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        open_app(page)

        set_player_name(page, "X", "Bar")
        set_player_name(page, "O", "Bar")  
        o_player_block = page.locator("#players li", has=page.locator("text=O"))
        o_error = o_player_block.locator("p.error-message")
        expect(o_error).to_be_visible()
        expect(o_error).to_contain_text("two players cant have the same name")

        expect(board_first_cell(page)).to_be_disabled()

        browser.close()


def test_name_must_be_at_least_3_chars():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        open_app(page)

        set_player_name(page, "X", "ab")
        x_player_block = page.locator("#players li", has=page.locator("text=X"))
        x_error = x_player_block.locator("p.error-message")
        expect(x_error).to_be_visible()
        expect(x_error).to_contain_text("atleast 3 characters")
        expect(board_first_cell(page)).to_be_disabled()

        browser.close()

def test_can_play_after_both_names_set():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        open_app(page)

        set_player_name(page, "X", "Alice")
        set_player_name(page, "O", "Bob")

        expect(error_caption(page)).not_to_be_visible()
        expect(board_first_cell(page)).to_be_enabled()

        browser.close()

