from playwright.sync_api import expect

URL = "http://localhost:5173"

def open_app(page):
    page.goto(URL)

def set_player_name(page, player_symbol, name):
    player_block = page.locator("li", has=page.locator(f"text={player_symbol}"))
    input_box = player_block.locator("input")
    input_box.fill(name)
    player_block.get_by_role("button", name="Save").click()

def board_first_cell(page):
    return page.locator("#game-board button").first

def error_caption(page):
    return page.locator("caption.error-message")
