from playwright.sync_api import Page

from pages.yoy.public.events_list_page import YoyEventsListPage


class TestYoyEventsListPage:
    def test_events_list_page_loaded(self, page: Page):
        events_list_page = YoyEventsListPage(page)

        events_list_page.open()
        events_list_page.expect_loaded()
        events_list_page.expect_required_elements_visible()
