from playwright.sync_api import Locator, expect

from pages.yoy.base_page import YoyBasePage


class YoyCreateCommunityPage(YoyBasePage):
    PATH = "/communities/new"
    UPLOAD_TIMEOUT_MS = 30 * 1000

    def open(self):
        self.open_url(self.PATH)

    @property
    def shell_header(self) -> Locator:
        return self.page.get_by_test_id("shell-header")

    @property
    def home_link(self) -> Locator:
        return self.page.locator(".inline-flex").first

    @property
    def page_heading(self) -> Locator:
        return self.page.get_by_test_id("shell-heading")

    @property
    def create_community_form(self) -> Locator:
        return self.page.get_by_test_id("community-create-form")

    @property
    def name_input(self) -> Locator:
        return self.page.get_by_test_id("community-name-input")

    @property
    def slug_input(self) -> Locator:
        return self.page.get_by_test_id("community-slug-input")

    @property
    def description_input(self) -> Locator:
        return self.page.get_by_test_id("community-description-input")

    @property
    def description_textarea(self) -> Locator:
        return self.description_input

    @property
    def cover_upload(self) -> Locator:
        return self.page.get_by_test_id("community-cover-upload")

    @property
    def cover_preview(self) -> Locator:
        return self.page.get_by_test_id("community-cover-preview")

    @property
    def cover_url_input(self) -> Locator:
        return self.page.get_by_test_id("community-cover-url-input")

    @property
    def cover_file_input(self) -> Locator:
        return self.cover_upload.locator("input[type='file']")

    @property
    def cover_upload_button(self) -> Locator:
        return self.page.get_by_test_id("community-cover-upload-btn")

    @property
    def image_upload_button(self) -> Locator:
        return self.cover_upload_button

    @property
    def cover_upload_status(self) -> Locator:
        return self.page.get_by_test_id("community-cover-upload-status")

    @property
    def manual_url_link(self) -> Locator:
        return self.page.locator(".group").filter(has_text="Вставити URL вручну")

    @property
    def cover_url_manual_input(self) -> Locator:
        return self.page.get_by_test_id("community-cover-url-manual-input")

    @property
    def unlisted_checkbox(self) -> Locator:
        return self.page.get_by_test_id("community-unlisted-input")

    @property
    def submit_button(self) -> Locator:
        return self.page.get_by_test_id("community-create-submit")

    @property
    def footer(self) -> Locator:
        return self.page.get_by_test_id("app-footer")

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
        return self.bottom_nav.get_by_role("link", name="Спільноти")

    @property
    def tickets_link(self) -> Locator:
        return self.bottom_nav.get_by_role("link", name="Квитки")

    @property
    def me_link(self) -> Locator:
        return self.bottom_nav.get_by_role("link", name="Я", exact=True)

    @property
    def me_tab_incomplete_dot(self) -> Locator:
        return self.page.get_by_test_id("me-tab-incomplete-dot")

    def fill_name(self, name: str):
        self.name_input.fill(name)

    def fill_slug(self, slug: str):
        self.slug_input.fill(slug)

    def fill_description(self, description: str):
        self.description_input.fill(description)

    def upload_cover(self, file_path: str):
        self.cover_file_input.set_input_files(file_path)

    def wait_for_cover_uploaded(self):
        expect(self.cover_url_input).not_to_have_value("", timeout=self.UPLOAD_TIMEOUT_MS)

    def create_community(self, name: str, slug: str, description: str):
        self.fill_name(name)
        self.fill_slug(slug)
        self.fill_description(description)
        self.submit_button.click()

    def create_community_with_cover(self, name: str, slug: str, description: str, cover_path: str):
        self.fill_name(name)
        self.fill_slug(slug)
        self.fill_description(description)
        self.upload_cover(cover_path)
        self.wait_for_cover_uploaded()
        self.submit_button.click()
