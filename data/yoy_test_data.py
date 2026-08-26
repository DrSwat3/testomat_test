from dataclasses import dataclass


BASE_URL = "https://test.yoy.events"
YOY_LOGIN_EMAIL = "samsungs20ultraoleksii@gmail.com"
YOY_AUTH_PROFILE = "samsungs20ultra"
YOY_SPARE_LOGIN_EMAIL = "oleksiisamsungs20fe@gmail.com"
YOY_SPARE_AUTH_PROFILE = "samsungs20fe"

VALID_COMMUNITY_NAME = "Autotest Community"
VALID_COMMUNITY_SLUG = "autotest-community"
VALID_COMMUNITY_DESCRIPTION = "Community created by Playwright test"

KHARKIV_COMMUNITY_NAME = "Kharkiv_the_Capital_of_the_World"
KHARKIV_COMMUNITY_SLUG_BASE = "kharkiv-the-capital-of-the-world"
KHARKIV_COMMUNITY_DESCRIPTION = (
    "Kharkiv residents believe their city is the best in the world. "
    "It remains one of the cleanest cities despite daily shelling, "
    "and it is still comfortable for living. In the opinion of Kharkiv residents, "
    "the city has the best parks, squares, and public spaces."
)


@dataclass(frozen=True)
class EventTestData:
    title: str
    slug_base: str
    description: str
    city: str
    country: str
    location: str


KHARKIV_EVENT_TEST_DATA = [
    EventTestData(
        title="Чортове колесо в парку Харкова",
        slug_base="kharkiv-ferris-wheel-park",
        description=(
            "Зустрічаємося у харківському парку, щоб покататися на чортовому колесі, "
            "подивитися на місто з висоти та провести вечір у спільноті людей, "
            "які люблять Харків."
        ),
        city="Харків",
        country="UA",
        location="Парк Харків, Харків",
    ),
    EventTestData(
        title="Прогулянка Сумською",
        slug_base="kharkiv-sumska-walk",
        description="Неформальна прогулянка центральною вулицею Харкова з розмовами про місто.",
        city="Харків",
        country="UA",
        location="вулиця Сумська, Харків",
    ),
    EventTestData(
        title="Кава біля Дзеркального струменя",
        slug_base="kharkiv-mirror-stream-coffee",
        description="Ранкова зустріч за кавою біля одного з найвідоміших символів Харкова.",
        city="Харків",
        country="UA",
        location="Дзеркальний струмінь, Харків",
    ),
    EventTestData(
        title="Вечір на площі Свободи",
        slug_base="kharkiv-freedom-square-evening",
        description="Спокійна вечірня зустріч на площі Свободи для знайомства учасників спільноти.",
        city="Харків",
        country="UA",
        location="Площа Свободи, Харків",
    ),
    EventTestData(
        title="Фото-прогулянка садом Шевченка",
        slug_base="kharkiv-shevchenko-garden-photo-walk",
        description="Прогулянка садом Шевченка з фотографіями міста, людей і зелених просторів.",
        city="Харків",
        country="UA",
        location="Сад Шевченка, Харків",
    ),
    EventTestData(
        title="Лекція про міські парки Харкова",
        slug_base="kharkiv-city-parks-talk",
        description="Розмова про парки Харкова, їхню історію, відновлення та майбутні події.",
        city="Харків",
        country="UA",
        location="Харків",
    ),
]

KHARKIV_FERRIS_WHEEL_EVENT = KHARKIV_EVENT_TEST_DATA[0]
