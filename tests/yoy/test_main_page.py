from playwright.sync_api import Page, expect

from pages.yoy.public.main_page import YoyMainPage


class TestYoyMainPage:
    def test_main_page_loaded(self, page: Page):
        main_page = YoyMainPage(page)
        failures = []

        main_page.open()

        self.check_url(
            "main page url",
            page,
            main_page.BASE_URL + main_page.PATH,
            failures,
        )

        visible_checks = {
            "shell header": main_page.shell_header,
            "logo link": main_page.logo_link,
            "hero title": main_page.hero_title,
            "hero section": main_page.hero_section,
            "events section": main_page.events_section,
            "first event card": main_page.first_event_card,
            "event card cover image": main_page.event_card_cover_image,
            "more events link": main_page.more_events_link,
            "visitor audience section": main_page.visitor_audience_section,
            "organizer audience section": main_page.organizer_audience_section,
            "organizer cta section": main_page.organizer_cta_section,
            "create community link": main_page.create_community_link,
            "communities section": main_page.communities_section,
            "first community card": main_page.first_community_card,
            "more communities link": main_page.more_communities_link,
            "marketing footer": main_page.marketing_footer,
            "app version": main_page.app_version,
            "privacy link": main_page.privacy_link,
            "terms link": main_page.terms_link,
            "bottom nav": main_page.bottom_nav,
            "overview link": main_page.overview_link,
            "events link": main_page.events_link,
            "communities link": main_page.communities_link,
            "tickets link": main_page.tickets_link,
            "me link": main_page.me_link,
        }

        for name, locator in visible_checks.items():
            self.check_visible(name, locator, failures)

        assert not failures, "Failed checks:\n" + "\n".join(failures)

    def check_url(self, name, page: Page, expected_url: str, failures: list[str]):
        try:
            expect(page).to_have_url(expected_url)
            print(f"PASS: {name}")
        except AssertionError as error:
            print(f"FAIL: {name}")
            failures.append(f"{name}: {error}")

    def check_visible(self, name, locator, failures: list[str]):
        try:
            expect(locator).to_be_visible()
            print(f"PASS: {name}")
        except AssertionError as error:
            print(f"FAIL: {name}")
            failures.append(f"{name}: {error}")
