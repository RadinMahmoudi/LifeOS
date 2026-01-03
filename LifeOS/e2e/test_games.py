import pytest


def test_memory_game_renders_cards(page, dev_server, create_user):
    """Memory game should render a grid of cards and allow restart (requires login)."""
    # Create test user via backend to avoid flaky registration UI
    create_user('testuser', 'password')

    # Log in via UI and wait for redirect to dashboard
    page.goto(f"{dev_server}/accounts/login/")
    page.fill('input[name="username"]', 'testuser')
    page.fill('input[name="password"]', 'password')
    with page.expect_navigation():
        page.click('button[type="submit"]')

    # Navigate to memory game (ensure trailing slash)
    page.goto(f"{dev_server}/games/play/memory/")
    page.wait_for_selector('#memGrid')
    page.wait_for_selector('.memory-card')
    assert page.locator('.memory-card').count() > 0

    # Click restart and ensure cards are still present
    page.click('#memRestart')
    page.wait_for_selector('.memory-card')
    assert page.locator('.memory-card').count() > 0
