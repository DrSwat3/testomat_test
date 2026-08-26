import re

from playwright.sync_api import Locator, expect

from data.yoy_test_data import EventTestData
from pages.yoy.base_page import YoyBasePage


class YoyNewEventStep1Page(YoyBasePage):
    UPLOAD_TIMEOUT_MS = 30 * 1000
    DEBUG_AFTER_NEXT_TIMEOUT_MS = 5 * 60 * 1000

    @property
    def home_link(self) -> Locator:
        return self.page.locator("a").first

    @property
    def page_heading(self) -> Locator:
        return self.page.get_by_text("Нова подія · 1/5")

    @property
    def title_input(self) -> Locator:
        return self.page.get_by_test_id("event-title-input")

    @property
    def slug_input(self) -> Locator:
        return self.page.get_by_test_id("event-slug-input")

    @property
    def description_input(self) -> Locator:
        return self.page.get_by_test_id("event-description-input")

    @property
    def cover_upload(self) -> Locator:
        return self.page.get_by_test_id("event-cover-upload")

    @property
    def cover_file_input(self) -> Locator:
        return self.cover_upload.locator("input[type='file']")

    @property
    def cover_url_input(self) -> Locator:
        return self.page.get_by_test_id("event-cover-url-input")

    @property
    def cover_upload_button(self) -> Locator:
        return self.page.get_by_test_id("event-cover-upload-btn")

    @property
    def cover_clear_button(self) -> Locator:
        return self.page.get_by_test_id("event-cover-clear-btn")

    @property
    def cover_upload_status(self) -> Locator:
        return self.page.get_by_test_id("event-cover-upload-status")

    @property
    def manual_url_link(self) -> Locator:
        return self.page.locator(".group").filter(has_text="Вставити URL вручну")

    @property
    def cover_url_manual_input(self) -> Locator:
        return self.page.get_by_test_id("event-cover-url-manual-input")

    @property
    def in_person_tab(self) -> Locator:
        return self.page.get_by_role("tab", name="В особистості")

    @property
    def online_tab(self) -> Locator:
        return self.page.get_by_role("tab", name="Онлайн")

    @property
    def hybrid_tab(self) -> Locator:
        return self.page.get_by_role("tab", name="Гібрид")

    @property
    def starts_at_input(self) -> Locator:
        return self.page.get_by_test_id("event-starts-at-input")

    @property
    def ends_at_input(self) -> Locator:
        return self.page.locator("input[type='datetime-local']").nth(1)

    @property
    def city_input(self) -> Locator:
        return self.page.get_by_test_id("event-city-input")

    @property
    def country_input(self) -> Locator:
        return self.page.get_by_test_id("event-country-input")

    @property
    def location_input(self) -> Locator:
        return self.page.get_by_test_id("event-location-input")

    @property
    def speakers_editor(self) -> Locator:
        return self.page.get_by_test_id("event-speakers-editor")

    @property
    def add_speaker_note(self) -> Locator:
        return self.page.get_by_test_id("add-speaker-draft-note")

    @property
    def add_speaker_button(self) -> Locator:
        return self.page.get_by_test_id("add-speaker-toggle")

    @property
    def next_button(self) -> Locator:
        return self.page.get_by_role("button", name="Далі")

    def expect_loaded(self):
        expect(self.page).to_have_url(
            re.compile(".*/events/new.*"),
            timeout=10 * 1000,
        )
        expect(self.title_input).to_be_visible()

    def expect_required_elements_visible(self):
        visible_elements = {
            "home link": self.home_link,
            "title input": self.title_input,
            "slug input": self.slug_input,
            "description input": self.description_input,
            "cover upload": self.cover_upload,
            "cover upload button": self.cover_upload_button,
            "cover upload status": self.cover_upload_status,
            "manual cover url link": self.manual_url_link,
            "in person tab": self.in_person_tab,
            "online tab": self.online_tab,
            "hybrid tab": self.hybrid_tab,
            "starts at input": self.starts_at_input,
            "ends at input": self.ends_at_input,
            "city input": self.city_input,
            "country input": self.country_input,
            "location input": self.location_input,
            "speakers editor": self.speakers_editor,
            "add speaker note": self.add_speaker_note,
            "add speaker button": self.add_speaker_button,
            "next button": self.next_button,
        }

        self.expect_elements_visible(visible_elements, "new event step 1")

    def fill_title(self, title: str):
        self.title_input.fill(title)

    def fill_slug(self, slug: str):
        self.slug_input.fill(slug)

    def fill_description(self, description: str):
        self.description_input.fill(description)

    def upload_cover(self, file_path: str):
        self.cover_file_input.set_input_files(file_path)

    def wait_for_cover_uploaded(self):
        expect(self.cover_url_input).not_to_have_value("", timeout=self.UPLOAD_TIMEOUT_MS)

    def choose_in_person(self):
        self.in_person_tab.click()

    def fill_location(self, city: str, country: str, location: str):
        self.city_input.fill(city)
        self.country_input.fill(country)
        self.location_input.fill(location)

    def fill_schedule(self, starts_at: str, ends_at: str):
        self.starts_at_input.fill(starts_at)
        self.ends_at_input.fill(ends_at)

    def fill_required_details(
        self,
        event_data: EventTestData,
        slug: str,
        cover_path: str,
        starts_at: str,
        ends_at: str,
    ):
        self.fill_title(event_data.title)
        self.fill_slug(slug)
        self.fill_description(event_data.description)
        self.upload_cover(cover_path)
        self.wait_for_cover_uploaded()
        self.choose_in_person()
        self.fill_schedule(starts_at, ends_at)
        self.fill_location(
            event_data.city,
            event_data.country,
            event_data.location,
        )

    def click_next(self):
        self.next_button.click()

    def wait_for_debug_after_next(self):
        self.page.wait_for_timeout(self.DEBUG_AFTER_NEXT_TIMEOUT_MS)
