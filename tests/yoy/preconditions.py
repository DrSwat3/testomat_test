from playwright.sync_api import Page

from pages.yoy.auth.me_page import YoyMePage
from pages.yoy.community.community_events_page import YoyCommunityEventsPage
from pages.yoy.event_creation.new_event_step1_page import YoyNewEventStep1Page


def open_new_event_step1_from_home(page: Page, community_name: str) -> YoyNewEventStep1Page:
    me_page = YoyMePage(page)
    community_events_page = YoyCommunityEventsPage(page)
    new_event_step1_page = YoyNewEventStep1Page(page)

    page.goto("https://test.yoy.events/")
    page.get_by_role("link", name="Я", exact=True).click()
    me_page.open_my_community_by_name(community_name)
    community_events_page.click_create_event()
    new_event_step1_page.expect_loaded()

    return new_event_step1_page
