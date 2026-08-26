from pages.yoy.base_page import YoyBasePage


class YoyCommunitiesPage(YoyBasePage):
    PATH = "/communities"

    def open(self):
        self.open_url(self.PATH)

    @property
    def logo_link(self):
        return self.page.get_by_role("link", name="йой!")

    @property
    def overview_link(self):
        return self.page.get_by_role("link", name="Огляд")

    @property
    def events_link(self):
        return self.page.get_by_role("link", name="Події")

    @property
    def communities_link(self):
        return self.page.get_by_role("link", name="Спільноти")

    @property
    def tickets_link(self):
        return self.page.get_by_role("link", name="Квитки")

    @property
    def me_link(self):
        return self.page.get_by_role("link", name="Я", exact=True)

    @property
    def page_heading(self):
        return self.page.get_by_role("heading", name="Спільноти")

    @property
    def communities_list(self):
        return self.page.get_by_test_id("communities-public-list")

    @property
    def community_cards(self):
        return self.page.get_by_test_id("community-public-card")

    @property
    def first_community_card(self):
        return self.community_cards.first

    @property
    def test_env_community_card(self):
        return self.community_cards.filter(has_text="Test Env Community").first

    @property
    def happy_path_community_card(self):
        return self.community_cards.filter(has_text="Happy Path Спільнота").first

    @property
    def popopo_community_card(self):
        return self.community_cards.filter(has_text="Popopo").first

    def community_card_by_name(self, name: str):
        return self.community_cards.filter(has_text=name).first

    def open_first_community(self):
        self.first_community_card.click()

    def open_community_by_name(self, name: str):
        self.community_card_by_name(name).click()
