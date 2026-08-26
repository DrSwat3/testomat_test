from datetime import datetime, timezone
from pathlib import Path

from playwright.sync_api import Page, expect

from data.yoy_test_data import (
    KHARKIV_COMMUNITY_DESCRIPTION,
    KHARKIV_COMMUNITY_NAME,
    KHARKIV_COMMUNITY_SLUG_BASE,
)
from pages.yoy.community.create_community_page import YoyCreateCommunityPage
from pages.yoy.community.created_community_page import YoyCreatedCommunityPage


KHARKIV_COVER_PATH = Path("assets/kharkiv_community_cover.png").resolve()


class TestYoyCreateCommunity:
    def test_should_create_community(self, authenticated_page: Page):
        page = authenticated_page
        create_community_page = YoyCreateCommunityPage(page)
        created_community_page = YoyCreatedCommunityPage(page)
        unique_suffix = datetime.now(timezone.utc).strftime("%Y%m%d%H%M%S")
        community_slug = f"{KHARKIV_COMMUNITY_SLUG_BASE}-{unique_suffix}"

        create_community_page.open()
        expect(page).to_have_url(create_community_page.BASE_URL + create_community_page.PATH)
        expect(create_community_page.create_community_form).to_be_visible()

        create_community_page.fill_name(KHARKIV_COMMUNITY_NAME)
        create_community_page.fill_slug(community_slug)
        create_community_page.fill_description(KHARKIV_COMMUNITY_DESCRIPTION)
        create_community_page.upload_cover(str(KHARKIV_COVER_PATH))

        create_community_page.wait_for_cover_uploaded()
        create_community_page.submit_button.click()

        created_community_page.wait_for_opened()
        print(f"DEBUG: created community page URL: {page.url}")
