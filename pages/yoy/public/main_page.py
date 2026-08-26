import re

from playwright.sync_api import Locator

from pages.yoy.base_page import YoyBasePage


class YoyMainPage(YoyBasePage):
    PATH = "/"

    def open(self):
        self.open_url(self.PATH)

    @property
    def shell_header(self) -> Locator:
        return self.page.get_by_test_id("shell-header")

    @property
    def logo_link(self) -> Locator:
        return self.page.locator(
            "div.public-marketing-shell > div.max-w-5xl.mx-auto "
            "> div.sticky.z-40 > a.inline-flex.shrink-0"
        )

    @property
    def shell_heading(self) -> Locator:
        return self.page.get_by_test_id("shell-heading")

    @property
    def hero_section(self) -> Locator:
        return self.page.get_by_test_id("landing-hero")

    @property
    def hero_title(self) -> Locator:
        return self.shell_heading

    @property
    def hero_subtitle(self) -> Locator:
        return self.hero_section.get_by_text("Обирай спільноту", exact=False)

    @property
    def events_section(self) -> Locator:
        return self.page.get_by_test_id("landing-events")

    @property
    def upcoming_events_section(self) -> Locator:
        return self.events_section

    @property
    def event_cards(self) -> Locator:
        return self.events_section.locator(".group")

    @property
    def first_event_card(self) -> Locator:
        return self.event_cards.first

    @property
    def event_card_cover_image(self) -> Locator:
        return self.page.get_by_test_id("event-card-cover-image").first

    @property
    def more_events_link(self) -> Locator:
        return self.page.get_by_role("link", name="Переглянути більше подій")

    @property
    def visitor_audience_section(self) -> Locator:
        return self.page.get_by_test_id("landing-audience-visitor")

    @property
    def organizer_audience_section(self) -> Locator:
        return self.page.get_by_test_id("landing-audience-organizer")

    @property
    def organizer_cta_section(self) -> Locator:
        return self.page.get_by_test_id("landing-organizer-cta")

    @property
    def create_community_link(self) -> Locator:
        return self.page.get_by_test_id("landing-create-community")

    @property
    def communities_section(self) -> Locator:
        return self.page.get_by_test_id("landing-communities")

    @property
    def community_cards(self) -> Locator:
        return self.communities_section.locator("a")

    @property
    def first_community_card(self) -> Locator:
        return self.community_cards.first

    @property
    def more_communities_link(self) -> Locator:
        return self.page.get_by_role("link", name="Переглянути більше спільнот")

    @property
    def marketing_footer(self) -> Locator:
        return self.page.get_by_test_id("public-marketing-footer")

    @property
    def app_version(self) -> Locator:
        return self.page.get_by_test_id("app-version")

    @property
    def privacy_link(self) -> Locator:
        return self.page.get_by_test_id("footer-privacy-link")

    @property
    def terms_link(self) -> Locator:
        return self.page.get_by_test_id("footer-terms-link")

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
        return self.bottom_nav.get_by_role("link", name=re.compile("Спільноти", re.I))

    @property
    def tickets_link(self) -> Locator:
        return self.bottom_nav.get_by_role("link", name="Квитки")

    @property
    def me_link(self) -> Locator:
        return self.bottom_nav.get_by_role("link", name="Я", exact=True)

    @property
    def about_service_link(self) -> Locator:
        return self.page.get_by_role("link", name="Про сервіс")

    @property
    def create_community_nav_link(self) -> Locator:
        return self.page.get_by_role("link", name=re.compile("Створити спільноту", re.I))

    def event_card_by_name(self, name: str) -> Locator:
        return self.events_section.get_by_role("link", name=name)

    def community_link_by_name(self, name: str) -> Locator:
        return self.communities_section.get_by_role("link", name=name)
