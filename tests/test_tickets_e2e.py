from pathlib import Path
from playwright.sync_api import Page, expect

PAGE_URL = Path("index.html").resolve().as_uri()


def test_successful_standard_order(page: Page):
    page.goto(PAGE_URL)

    page.locator("#name").fill("Алия")
    page.locator("#quantity").fill("2")

    page.get_by_role("button", name="Купить билеты").click()

    message = page.locator("#message")

    expect(message).to_be_visible()
    expect(message).to_contain_text("Спасибо, Алия!")
    expect(message).to_contain_text("3000 тг")


def test_vip_ticket_pricing(page: Page):
    page.goto(PAGE_URL)

    page.locator("#name").fill("Дамир")
    page.locator("#ticket").select_option("vip")
    page.locator("#quantity").fill("2")

    page.get_by_role("button", name="Купить билет").click()

    message = page.locator("#message")
    expect(message).to_contain_text("6000")


def test_empty_name_shows_error(page: Page):
    page.goto(PAGE_URL)

    page.locator("#name").fill("")
    page.locator("#quantity").fill("1")

    page.get_by_role("button", name="Купить билет").click()

    message = page.locator("#message")
    expect(message).to_be_visible()
    expect(message).not_to_contain_text("Билеты оформлены")


def test_negative_or_zero_quantity_shows_error(page: Page):
    page.goto(PAGE_URL)

    page.locator("#name").fill("Тимур")
    page.locator("#quantity").fill("-3")

    page.get_by_role("button", name="Купить билет").click()

    message = page.locator("#message")
    expect(message).to_be_visible()
    expect(message).to_contain_text("Количество билетов должно быть не меньше 1!")
