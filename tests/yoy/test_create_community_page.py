from playwright.sync_api import Page, expect

from pages.yoy.community.create_community_page import YoyCreateCommunityPage


class TestYoyCreateCommunityPage:
    def test_create_community_page_loaded(self, authenticated_page: Page):
        page = authenticated_page
        create_community_page = YoyCreateCommunityPage(page)
        failures = []

        self.open_create_community_page(create_community_page)

        self.check_url(
            "create community page url",
            page,
            create_community_page.BASE_URL + create_community_page.PATH,
            failures,
        )

        visible_checks = {
            "shell header": create_community_page.shell_header,
            "home link": create_community_page.home_link,
            "page heading": create_community_page.page_heading,
            "create community form": create_community_page.create_community_form,
            "community name input": create_community_page.name_input,
            "community slug input": create_community_page.slug_input,
            "community description input": create_community_page.description_input,
            "community cover upload": create_community_page.cover_upload,
            "community cover preview": create_community_page.cover_preview,
            "community cover upload button": create_community_page.cover_upload_button,
            "community cover upload status": create_community_page.cover_upload_status,
            "manual cover url link": create_community_page.manual_url_link,
            "unlisted checkbox": create_community_page.unlisted_checkbox,
            "create community submit": create_community_page.submit_button,
            "footer": create_community_page.footer,
            "app version": create_community_page.app_version,
            "footer privacy link": create_community_page.privacy_link,
            "footer terms link": create_community_page.terms_link,
            "bottom nav": create_community_page.bottom_nav,
            "overview link": create_community_page.overview_link,
            "events link": create_community_page.events_link,
            "communities link": create_community_page.communities_link,
            "tickets link": create_community_page.tickets_link,
            "me link": create_community_page.me_link,
        }

        for name, locator in visible_checks.items():
            self.check_visible(name, locator, failures)

        assert not failures, "Failed checks:\n" + "\n".join(failures)

    def open_create_community_page(self, create_community_page: YoyCreateCommunityPage):
        print("INFO: opening create community page in authorized Chrome profile.")
        create_community_page.open()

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
