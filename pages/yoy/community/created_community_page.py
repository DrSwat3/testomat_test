from playwright.sync_api import expect

from pages.yoy.base_page import YoyBasePage


class YoyCreatedCommunityPage(YoyBasePage):
    OPEN_TIMEOUT_MS = 30 * 1000
    DEBUG_AFTER_OPEN_TIMEOUT_MS = 5 * 60 * 1000

    def wait_for_opened(self):
        expect(self.page).not_to_have_url(
            self.BASE_URL + "/communities/new",
            timeout=self.OPEN_TIMEOUT_MS,
        )

    def wait_for_debug_after_open(self):
        self.page.wait_for_timeout(self.DEBUG_AFTER_OPEN_TIMEOUT_MS)
