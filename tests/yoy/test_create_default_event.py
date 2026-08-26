from datetime import datetime, timedelta, timezone
from pathlib import Path

from playwright.sync_api import Page

from data.yoy_test_data import KHARKIV_COMMUNITY_NAME, KHARKIV_FERRIS_WHEEL_EVENT
from pages.yoy.event_creation.new_event_step2_page import YoyNewEventStep2Page
from pages.yoy.event_creation.new_event_step3_page import YoyNewEventStep3Page
from pages.yoy.event_creation.new_event_step4_page import YoyNewEventStep4Page
from pages.yoy.event_creation.new_event_step5_page import YoyNewEventStep5Page
from tests.yoy.preconditions import open_new_event_step1_from_home


KHARKIV_FERRIS_WHEEL_COVER_PATH = Path("assets/kharkiv_ferris_wheel_event_cover.png").resolve()


class TestYoyCreateDefaultEvent:
    def test_should_create_default_event(self, authenticated_page: Page):
        page = authenticated_page
        now = datetime.now(timezone.utc)
        event_date = now + timedelta(days=1)
        unique_suffix = now.strftime("%Y%m%d%H%M%S")
        event_slug = f"{KHARKIV_FERRIS_WHEEL_EVENT.slug_base}-{unique_suffix}"
        starts_at = event_date.strftime("%Y-%m-%dT18:00")
        ends_at = event_date.strftime("%Y-%m-%dT20:00")

        new_event_step1_page = open_new_event_step1_from_home(page, KHARKIV_COMMUNITY_NAME)
        new_event_step2_page = YoyNewEventStep2Page(page)
        new_event_step3_page = YoyNewEventStep3Page(page)
        new_event_step4_page = YoyNewEventStep4Page(page)
        new_event_step5_page = YoyNewEventStep5Page(page)

        new_event_step1_page.expect_required_elements_visible()
        new_event_step1_page.fill_required_details(
            KHARKIV_FERRIS_WHEEL_EVENT,
            event_slug,
            str(KHARKIV_FERRIS_WHEEL_COVER_PATH),
            starts_at,
            ends_at,
        )
        new_event_step1_page.click_next()

        new_event_step2_page.expect_loaded()
        new_event_step2_page.expect_required_elements_visible()
        new_event_step2_page.click_next()

        new_event_step3_page.expect_loaded()
        new_event_step3_page.expect_required_elements_visible()
        new_event_step3_page.click_next()

        new_event_step4_page.expect_loaded()
        new_event_step4_page.expect_required_elements_visible()
        new_event_step4_page.click_next()

        new_event_step5_page.expect_loaded()
        new_event_step5_page.expect_required_elements_visible()
        new_event_step5_page.click_publish()

        print(f"DEBUG: page URL after event publish: {page.url}")
