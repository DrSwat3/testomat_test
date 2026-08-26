import re

from playwright.sync_api import Locator, expect

from pages.yoy.base_page import YoyBasePage


class YoyCommunityEventsPage(YoyBasePage):
    @property
    def create_event_button(self) -> Locator:
        return self.page.get_by_role("button", name=re.compile("Створити подію"))

    @property
    def create_event_link(self) -> Locator:
        return self.page.get_by_role("link", name=re.compile("Створити подію"))

    def click_create_event(self):
        if self.is_visible(self.create_event_link):
            self.create_event_link.click()
            return

        expect(self.create_event_button).to_be_visible()
        self.create_event_button.click()
