from selenium.webdriver.common.by import By


BUTTON_ENTRY_AND_REGISTRATION = (By.XPATH, "//button[text()='Вход и регистрация']")
BUTTON_NO_ACCOUNT = (By.XPATH, "//button[text()='Нет аккаунта']")
BUTTON_ENTRY = (By.XPATH, "//button[text()='Войти']")
ENTRY_PAGE = (By.CSS_SELECTOR, "h1.h1")
INPUT_EMAIL = (By.XPATH, "//input[@placeholder='Введите Email']")
INPUT_PASSWORD = (By.XPATH, "//input[@placeholder='Пароль']")
INPUT_RETURN_PASSWORD = (By.XPATH, "//input[@placeholder='Повторите пароль']")
BUTTON_CREATE_ACCOUNT = (By.XPATH, "//button[text()='Создать аккаунт']")

NAME_USER = (By.CSS_SELECTOR, "h3.profileText.name") #Имя пользователя
AVATAR = (By.CSS_SELECTOR, "svg.svgSmall") #Аватар
BUTTON_EXIT = (By.XPATH, "//button[text()='Выйти']")



REGISTRATION_ERROR_TEXT = (By.CSS_SELECTOR, "span.input_span__yWPqB")
BORDER_INPUT_ELEMENT = (By.XPATH, "//div[contains(@class,'input_inputError')]")

BUTTON_ADD_AD = (By.XPATH, "//button[text()='Разместить объявление']")
MODAL_WINDOW = (By.CSS_SELECTOR, "form.popUp_shell__LuyqR")
HEADER_MODAL_WIND = (By.CSS_SELECTOR, "h1.h1")
HEADER_NEW_AD = (By.XPATH, "//h1[text()='Новое объявление']")

#Форма создания объявления


INPUT_AD_NAME = (By.XPATH, "//input[@placeholder='Название']")
DROPDOWN_CATEGORY_AD = (
    By.XPATH,
    "//input[@name='category']/following-sibling::button[@type='button']"
) #Селектор категории
SELECT_CATEGORY_AUTO = (
    By.XPATH,
    "//button[@type='button'][.//span[normalize-space()='Авто'] or normalize-space()='Авто']"
) #Выбор категории из дропдауна
WIND_WITH_DROPDOWN_CATEGORY = (By.CSS_SELECTOR, 'div.dropDownMenu_optionsMobile__LmXZM')

DROPDOWN_CITY_AD = (By.CSS_SELECTOR, "input[name='city'] + button") #Селектор города
SELECT_CITY_SPB = (By.XPATH, "//button[@type='button'][.//span[normalize-space()='Санкт-Петербург'] or normalize-space()='Санкт-Петербург']") #Выбор города из дропдауна 

RADIOBUTTON_STATE_UNPUT = (By.CSS_SELECTOR, "div.radioUnput_inputRegular__FbVbr") #Радиобаттон Новый/БУ
DESCRIPTION_AD = (By.XPATH, "//textarea[@name='description']") #Поле описание
PRICE_AD = (By.XPATH, "//input[@name='price']") #Поле стоимость
BUTTON_PUBLISH = (By.XPATH, "//button[text()='Опубликовать']") #Кнопка опубликовать


INPUT_FINDER = (By.XPATH, "//div[.//input[@name='name' and contains(@placeholder,'Я хочу купить')]]") #Поисковая строка

HEADER_MY_AD = (By.XPATH, "//h1[text()='Мои объявления']")
CARDS_MY_AD = (By.CSS_SELECTOR, "div.card div.about h2.h2")



