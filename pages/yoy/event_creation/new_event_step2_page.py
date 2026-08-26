import re

from playwright.sync_api import Locator, expect

from pages.yoy.base_page import YoyBasePage


class YoyNewEventStep2Page(YoyBasePage):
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
    def pricing_mode_section(self) -> Locator:
        return self.page.get_by_test_id("event-pricing-mode-section")

    @property
    def pricing_mode_control(self) -> Locator:
        return self.page.get_by_test_id("event-pricing-mode-control")

    @property
    def free_pricing_radio(self) -> Locator:
        return self.page.get_by_test_id("event-pricing-mode-free")

    @property
    def paid_pricing_radio(self) -> Locator:
        return self.page.get_by_test_id("event-pricing-mode-paid")

    @property
    def ticket_delivery_settings(self) -> Locator:
        return self.page.get_by_test_id("ticket-delivery-settings")

    @property
    def donation_event_checkbox(self) -> Locator:
        return self.page.get_by_test_id("donation-event-checkbox")

    @property
    def post_ticket_action_checkbox(self) -> Locator:
        return self.page.get_by_test_id("post-ticket-action-checkbox")

    @property
    def all_tickets_at_once_radio(self) -> Locator:
        return self.page.get_by_label("Всі квитки одразу")

    @property
    def manual_waves_radio(self) -> Locator:
        return self.page.get_by_label("Хвилями вручну")

    @property
    def automatic_waves_radio(self) -> Locator:
        return self.page.get_by_label("Хвилями автоматично")

    @property
    def ticket_editor_workspace(self) -> Locator:
        return self.page.get_by_test_id("ticket-editor-workspace")

    @property
    def ticket_type_card(self) -> Locator:
        return self.page.get_by_test_id("ticket-type-card")

    @property
    def ticket_edit_button(self) -> Locator:
        return self.page.get_by_test_id("ticket-edit-button")

    @property
    def add_ticket_button(self) -> Locator:
        return self.page.get_by_test_id("add-ticket-toggle")

    @property
    def back_link(self) -> Locator:
        return self.page.get_by_role("link", name="Назад")

    @property
    def next_button(self) -> Locator:
        return self.page.get_by_role("button", name=re.compile("Далі", re.I))

    def expect_loaded(self):
        expect(self.page).to_have_url(re.compile(".*/settings.*"), timeout=10 * 1000)
        expect(self.pricing_mode_section).to_be_visible()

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
            "pricing mode section": self.pricing_mode_section,
            "pricing mode control": self.pricing_mode_control,
            "free pricing radio": self.free_pricing_radio,
            "paid pricing radio": self.paid_pricing_radio,
            "ticket delivery settings": self.ticket_delivery_settings,
            "donation event checkbox": self.donation_event_checkbox,
            "post ticket action checkbox": self.post_ticket_action_checkbox,
            "all tickets at once radio": self.all_tickets_at_once_radio,
            "manual waves radio": self.manual_waves_radio,
            "automatic waves radio": self.automatic_waves_radio,
            "ticket editor workspace": self.ticket_editor_workspace,
            "add ticket button": self.add_ticket_button,
            "back link": self.back_link,
            "next button": self.next_button,
        }

        self.expect_elements_visible(visible_elements, "new event step 2")

    def choose_free_pricing(self):
        self.free_pricing_radio.check()

    def choose_paid_pricing(self):
        self.paid_pricing_radio.check()

    def set_donation_event(self, checked: bool):
        self.donation_event_checkbox.set_checked(checked)

    def set_post_ticket_action(self, checked: bool):
        self.post_ticket_action_checkbox.set_checked(checked)

    def choose_all_tickets_at_once(self):
        self.all_tickets_at_once_radio.check()

    def choose_manual_waves(self):
        self.manual_waves_radio.check()

    def choose_automatic_waves(self):
        self.automatic_waves_radio.check()

    def click_add_ticket(self):
        self.add_ticket_button.click()

    def click_next(self):
        self.next_button.click()
        expect(self.page).to_have_url(re.compile(".*[?&]step=3.*"), timeout=10 * 1000)
