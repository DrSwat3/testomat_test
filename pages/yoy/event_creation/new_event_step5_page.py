import re

from playwright.sync_api import Locator, expect

from pages.yoy.base_page import YoyBasePage


class YoyNewEventStep5Page(YoyBasePage):
    DEBUG_AFTER_PUBLISH_TIMEOUT_MS = 5 * 60 * 1000

    @property
    def home_link(self) -> Locator:
        return self.page.locator("a").first

    @property
    def preview_link(self) -> Locator:
        return self.page.get_by_role("link", name="Перегляд")

    @property
    def assistant_button(self) -> Locator:
        return self.page.get_by_test_id("assistant-trigger")

    @property
    def step_1_link(self) -> Locator:
        return self.page.get_by_test_id("wizard-step-link-1")

    @property
    def step_2_link(self) -> Locator:
        return self.page.get_by_test_id("wizard-step-link-2")

    @property
    def step_3_link(self) -> Locator:
        return self.page.get_by_test_id("wizard-step-link-3")

    @property
    def step_4_link(self) -> Locator:
        return self.page.get_by_test_id("wizard-step-link-4")

    @property
    def step_5_link(self) -> Locator:
        return self.page.get_by_test_id("wizard-step-link-5")

    @property
    def open_preview_link(self) -> Locator:
        return self.page.get_by_role("link", name="Відкрити прев'ю сторінки")

    @property
    def main_summary_link(self) -> Locator:
        return self.page.get_by_role("link").filter(has_text="Основне").first

    @property
    def tickets_summary_link(self) -> Locator:
        return self.page.get_by_role("link").filter(has_text="Квитки").first

    @property
    def interactions_summary_link(self) -> Locator:
        return self.page.get_by_role("link").filter(has_text="Взаємодії").first

    @property
    def registration_form_summary_link(self) -> Locator:
        return self.page.get_by_role("link").filter(has_text="Форма реєстрації").first

    @property
    def visibility_control(self) -> Locator:
        return self.page.locator(".block").filter(has_text="Публічно").first

    @property
    def more_actions_details(self) -> Locator:
        return self.page.locator(".group").filter(has_text="Більше дій над подією")

    @property
    def more_actions_summary(self) -> Locator:
        return self.page.get_by_test_id("event-more-actions")

    @property
    def delete_draft_button(self) -> Locator:
        return self.page.get_by_test_id("event-delete-button")

    @property
    def back_link(self) -> Locator:
        return self.page.get_by_role("link", name="Назад")

    @property
    def publish_button(self) -> Locator:
        return self.page.get_by_role("button", name=re.compile("Опублікуй", re.I))

    def expect_loaded(self):
        expect(self.page).to_have_url(re.compile(".*[?&]step=5.*"), timeout=10 * 1000)
        expect(self.publish_button).to_be_visible()

    def expand_more_actions(self):
        if self.more_actions_details.get_attribute("open") is None:
            self.more_actions_summary.click()

    def expect_required_elements_visible(self):
        self.expand_more_actions()

        visible_elements = {
            "home link": self.home_link,
            "preview link": self.preview_link,
            "assistant button": self.assistant_button,
            "step 1 link": self.step_1_link,
            "step 2 link": self.step_2_link,
            "step 3 link": self.step_3_link,
            "step 4 link": self.step_4_link,
            "step 5 link": self.step_5_link,
            "open preview link": self.open_preview_link,
            "main summary link": self.main_summary_link,
            "tickets summary link": self.tickets_summary_link,
            "interactions summary link": self.interactions_summary_link,
            "registration form summary link": self.registration_form_summary_link,
            "visibility control": self.visibility_control,
            "more actions details": self.more_actions_details,
            "more actions summary": self.more_actions_summary,
            "delete draft button": self.delete_draft_button,
            "back link": self.back_link,
            "publish button": self.publish_button,
        }

        self.expect_elements_visible(visible_elements, "new event step 5")

    def click_publish(self):
        self.publish_button.click()

    def wait_for_debug_after_publish(self):
        self.page.wait_for_timeout(self.DEBUG_AFTER_PUBLISH_TIMEOUT_MS)
