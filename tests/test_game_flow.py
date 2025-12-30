from playwright.sync_api import sync_playwright, expect
from tests.helpers import open_app, set_player_name

def click_cell(page, r, c):
    page.locator("#game-board tr").nth(r).locator("button").nth(c).click()

def test_x_wins_shows_game_over_message():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        open_app(page)
        set_player_name(page, "X", "Bar")
        set_player_name(page, "O", "Bob")

        click_cell(page, 0, 0)  # X
        click_cell(page, 1, 0)  # O
        click_cell(page, 0, 1)  # X
        click_cell(page, 1, 1)  # O
        click_cell(page, 0, 2)  # X wins

        game_over = page.locator("#game-over")
        expect(game_over).to_be_visible()
        expect(game_over).to_contain_text("won the game")

        browser.close()

def test_game_can_end_in_draw():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        open_app(page)
        set_player_name(page, "X", "Bar")
        set_player_name(page, "O", "Bob")
        click_cell(page, 0, 0)
        click_cell(page, 0, 1)
        click_cell(page, 0, 2)
        click_cell(page, 1, 1)
        click_cell(page, 1, 0)
        click_cell(page, 2, 0)
        click_cell(page, 2, 1)
        click_cell(page, 2, 2)
        click_cell(page, 1, 2)
        game_over = page.locator("#game-over")
        expect(game_over).to_be_visible()
        expect(game_over).to_contain_text("This is a draw")
        expect(game_over).not_to_contain_text("won the game")

        browser.close()
