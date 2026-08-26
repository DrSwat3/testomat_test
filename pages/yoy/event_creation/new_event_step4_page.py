import re

from playwright.sync_api import Locator, expect

from pages.yoy.base_page import YoyBasePage


class YoyNewEventStep4Page(YoyBasePage):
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
    def name_field_checkbox(self) -> Locator:
        return self.page.get_by_test_id("standard-field-name")

    @property
    def lastname_field_checkbox(self) -> Locator:
        return self.page.get_by_test_id("standard-field-lastname")

    @property
    def phone_field_checkbox(self) -> Locator:
        return self.page.get_by_test_id("standard-field-phone")

    @property
    def add_field_details(self) -> Locator:
        return self.page.locator("#add_field_details")

    @property
    def add_field_label_input(self) -> Locator:
        return self.page.get_by_placeholder("Наприклад: Розмір футболки")

    @property
    def text_field_tab(self) -> Locator:
        return self.page.get_by_role("tab", name="Текст")

    @property
    def paragraph_field_tab(self) -> Locator:
        return self.page.get_by_role("tab", name="Абзац")

    @property
    def select_field_tab(self) -> Locator:
        return self.page.get_by_role("tab", name="Вибір")

    @property
    def checkbox_field_tab(self) -> Locator:
        return self.page.get_by_role("tab", name="Прапорець")

    @property
    def required_field_checkbox(self) -> Locator:
        return self.page.get_by_label("Обов'язкове поле")

    @property
    def add_custom_field_button(self) -> Locator:
        return self.page.get_by_role("button", name=re.compile("Додати додаткове поле", re.I))

    @property
    def cancel_edit_button(self) -> Locator:
        return self.page.get_by_role("button", name=re.compile("Скасувати редагування", re.I))

    @property
    def back_link(self) -> Locator:
        return self.page.get_by_role("link", name="Назад")

    @property
    def next_button(self) -> Locator:
        return self.page.get_by_role("button", name=re.compile("Далі", re.I))

    def expect_loaded(self):
        expect(self.page).to_have_url(re.compile(".*[?&]step=4.*"), timeout=10 * 1000)
        expect(self.name_field_checkbox).to_be_visible()

    def expand_add_field_details(self):
        if self.add_field_details.get_attribute("open") is None:
            self.add_field_details.click()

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
            "name field checkbox": self.name_field_checkbox,
            "lastname field checkbox": self.lastname_field_checkbox,
            "phone field checkbox": self.phone_field_checkbox,
            "add field details": self.add_field_details,
            "back link": self.back_link,
            "next button": self.next_button,
        }

        self.expect_elements_visible(visible_elements, "new event step 4")

    def expect_add_field_form_visible(self):
        self.expand_add_field_details()

        visible_elements = {
            "add field label input": self.add_field_label_input,
            "text field tab": self.text_field_tab,
            "paragraph field tab": self.paragraph_field_tab,
            "select field tab": self.select_field_tab,
            "checkbox field tab": self.checkbox_field_tab,
            "required field checkbox": self.required_field_checkbox,
            "add custom field button": self.add_custom_field_button,
            "cancel edit button": self.cancel_edit_button,
        }

        self.expect_elements_visible(visible_elements, "new event step 4 add field form")

    def set_name_required(self, checked: bool):
        self.name_field_checkbox.set_checked(checked)

    def set_lastname_required(self, checked: bool):
        self.lastname_field_checkbox.set_checked(checked)

    def set_phone_required(self, checked: bool):
        self.phone_field_checkbox.set_checked(checked)

    def fill_custom_field_label(self, label: str):
        self.add_field_label_input.fill(label)

    def choose_text_field(self):
        self.text_field_tab.click()

    def choose_paragraph_field(self):
        self.paragraph_field_tab.click()

    def choose_select_field(self):
        self.select_field_tab.click()

    def choose_checkbox_field(self):
        self.checkbox_field_tab.click()

    def set_custom_field_required(self, checked: bool):
        self.required_field_checkbox.set_checked(checked)

    def click_add_custom_field(self):
        self.add_custom_field_button.click()

    def click_next(self):
        if self.add_field_details.get_attribute("open") is not None:
            self.add_field_details.click()
        self.next_button.click()
        expect(self.page).to_have_url(re.compile(".*[?&]step=5.*"), timeout=10 * 1000)
