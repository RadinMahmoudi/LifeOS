import pytest


def test_shahab_and_mehdi_redirect_to_login(page, dev_server):
    """Anonymous visitors clicking Shahab/Mehdi should be redirected to login (next -> dashboard)."""
    page.goto(dev_server)

    # Mehdi: click the button to reveal the message, then click the message
    page.wait_for_selector('#btnMehdi')
    page.click('#btnMehdi')
    page.wait_for_selector('#mehdiMessage', state='visible')
    page.click('#mehdiMessage')
    assert '/accounts/login/' in page.url

    # Back to landing
    page.goto(dev_server)

    # Shahab: click the button to reveal the message, then click the message
    page.wait_for_selector('#btnShahab')
    page.click('#btnShahab')
    page.wait_for_selector('#shahabMessage', state='visible')
    page.click('#shahabMessage')
    assert '/accounts/login/' in page.url
