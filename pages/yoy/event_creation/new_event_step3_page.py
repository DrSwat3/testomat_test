import re

from playwright.sync_api import Locator, expect

from pages.yoy.base_page import YoyBasePage


class YoyNewEventStep3Page(YoyBasePage):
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
    def interactions_step(self) -> Locator:
        return self.page.get_by_test_id("wizard-step-interactions")

    @property
    def networking_checkbox(self) -> Locator:
        return self.page.get_by_test_id("enable-networking-checkbox")

    @property
    def chat_config(self) -> Locator:
        return self.page.get_by_test_id("wizard-chat-config")

    @property
    def chat_enabled_checkbox(self) -> Locator:
        return self.page.get_by_test_id("wizard-chat-enabled-checkbox")

    @property
    def find_person_game_settings(self) -> Locator:
        return self.page.get_by_test_id("find-person-game-settings")

    @property
    def find_person_game_checkbox(self) -> Locator:
        return self.page.get_by_test_id("enable-find-person-game-checkbox")

    @property
    def facts_per_card_select(self) -> Locator:
        return self.page.get_by_test_id("find-person-facts-per-card-select")

    @property
    def back_link(self) -> Locator:
        return self.page.get_by_role("link", name="Назад")

    @property
    def next_button(self) -> Locator:
        return self.page.get_by_role("button", name=re.compile("Далі", re.I))

    def expect_loaded(self):
        expect(self.page).to_have_url(re.compile(".*/settings.*"), timeout=10 * 1000)
        expect(self.interactions_step).to_be_visible()

    def expect_required_elements_visible(self):
        visible_elements = {
            "home link": self.home_link,
            "preview link": self.preview_link,
            "assistant button": self.assistant_button,
            "step 1 link": self.step_1_link,
            "step 2 link": self.step_2_link,
            "step 3 link": self.step_3_link,
            "step 4 link": self.step_4_link,
            "step 5 link": self.step_5_link,
            "interactions step": self.interactions_step,
            "networking checkbox": self.networking_checkbox,
            "chat config": self.chat_config,
            "chat enabled checkbox": self.chat_enabled_checkbox,
            "find person game settings": self.find_person_game_settings,
            "find person game checkbox": self.find_person_game_checkbox,
            "facts per card select": self.facts_per_card_select,
            "back link": self.back_link,
            "next button": self.next_button,
        }

        self.expect_elements_visible(visible_elements, "new event step 3")

    def set_networking_enabled(self, checked: bool):
        self.networking_checkbox.set_checked(checked)

    def set_chat_enabled(self, checked: bool):
        self.chat_enabled_checkbox.set_checked(checked)

    def set_find_person_game_enabled(self, checked: bool):
        self.find_person_game_checkbox.set_checked(checked)

    def select_facts_per_card(self, value: str):
        self.facts_per_card_select.select_option(value)

    def click_next(self):
        self.next_button.click()
        expect(self.page).to_have_url(re.compile(".*[?&]step=4.*"), timeout=10 * 1000)
