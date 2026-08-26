import re

from playwright.sync_api import Locator, expect

from pages.yoy.base_page import YoyBasePage


class YoyEventsListPage(YoyBasePage):
    PATH = "/events"

    def open(self):
        self.open_url(self.PATH)

    @property
    def page_heading(self) -> Locator:
        return self.page.get_by_role("heading", name="Події")

    @property
    def upcoming_tab(self) -> Locator:
        return self.page.get_by_text(re.compile("Майбутні"))

    @property
    def past_tab(self) -> Locator:
        return self.page.get_by_text(re.compile("Минулі"))

    @property
    def city_filter(self) -> Locator:
        return self.page.get_by_text("Місто")

    @property
    def event_cards(self) -> Locator:
        return self.page.locator("a[href*='/']").filter(
            has=self.page.get_by_text(re.compile("·"))
        )

    @property
    def first_event_card(self) -> Locator:
        return self.event_cards.first

    @property
    def more_events_link(self) -> Locator:
        return self.page.get_by_role("link", name="Переглянути більше подій")

    @property
    def create_community_link(self) -> Locator:
        return self.page.get_by_role("link", name="Створити спільноту").first

    @property
    def footer_privacy_link(self) -> Locator:
        return self.page.get_by_role("link", name="Політика")

    @property
    def footer_terms_link(self) -> Locator:
        return self.page.get_by_role("link", name="Умови")

    @property
    def bottom_nav(self) -> Locator:
        return self.page.get_by_test_id("bottom-nav")

    @property
    def overview_link(self) -> Locator:
        return self.bottom_nav.get_by_role("link", name="Огляд")

    @property
    def events_link(self) -> Locator:
        return self.bottom_nav.get_by_role("link", name="Події")

    @property
    def communities_link(self) -> Locator:
        return self.bottom_nav.get_by_role("link", name="Спільноти")

    @property
    def tickets_link(self) -> Locator:
        return self.bottom_nav.get_by_role("link", name="Квитки")

    @property
    def me_link(self) -> Locator:
        return self.bottom_nav.get_by_role("link", name="Я", exact=True)

    def expect_loaded(self):
        expect(self.page).to_have_url(self.BASE_URL + self.PATH)
        expect(self.page_heading).to_be_visible()

    def expect_required_elements_visible(self):
        visible_elements = {
            "page heading": self.page_heading,
            "upcoming tab": self.upcoming_tab,
            "past tab": self.past_tab,
            "city filter": self.city_filter,
            "first event card": self.first_event_card,
            "more events link": self.more_events_link,
            "create community link": self.create_community_link,
            "footer privacy link": self.footer_privacy_link,
            "footer terms link": self.footer_terms_link,
            "bottom nav": self.bottom_nav,
            "overview link": self.overview_link,
            "events link": self.events_link,
            "communities link": self.communities_link,
            "tickets link": self.tickets_link,
            "me link": self.me_link,
        }

        self.expect_elements_visible(visible_elements, "events list page")
