from playwright.sync_api import Page, expect

from pages.yoy.public.communities_page import YoyCommunitiesPage


class TestYoyCommunitiesPage:
    def test_communities_page_loaded(self, page: Page):
        communities_page = YoyCommunitiesPage(page)

        communities_page.open()

        expect(page).to_have_url(communities_page.BASE_URL + communities_page.PATH)
        expect(communities_page.logo_link).to_be_visible()
        expect(communities_page.page_heading).to_be_visible()
        expect(communities_page.communities_list).to_be_visible()
        expect(communities_page.first_community_card).to_be_visible()
        expect(communities_page.overview_link).to_be_visible()
        expect(communities_page.events_link).to_be_visible()
        expect(communities_page.communities_link).to_be_visible()
        expect(communities_page.tickets_link).to_be_visible()
        expect(communities_page.me_link).to_be_visible()
