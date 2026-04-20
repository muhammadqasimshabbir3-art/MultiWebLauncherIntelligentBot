"""Locators for web automation."""


class GeoNewsLocator:
    """Locator of geo news."""

    youtube_url = "https://www.youtube.com"
    search_locator = '//input[@name="search_query"]'
    click_search_locator = "//button[contains(@title, 'Search') and contains(@aria-label, 'Search')]"
    click_geo_locator = (
        "//yt-formatted-string[@id='text' and contains(@class, 'ytd-channel-name') and text()='Geo News']"
    )
    click_videos_geo_locator = "//*[@id='thumbnail']//img"


class ZindiLocator:
    """Zindi website locator."""

    zindi_url = "https://zindi.africa/competitions"
    zindi_signin_button = "//span[contains(text(), 'Sign in')]"
    zindi_user_name = "/html/body//input[@name='username']"
    zindi_user_password = "//input[contains(@class, 'TextInput__base') and @name='password']"
    zindi_signin = "//span[contains(@class, 'Button__inner') and text()='Sign In']"
    zindi_competition = "//a[text()='Compete']"
    zindi_submission = "//a[contains(text(), 'Submissions')]"
    zindi_submission_page = "/html/body//div[@class='Contained__contained___ptUdS']"
    download_button = "//div[contains(@class,'Row__file')]//a[contains(@href,'.csv')]"
    popup_accept = "//button[normalize-space()='Accept']"
    cross_login_popup = "//div[contains(@class,'BadgeModal__close')]"


class KaggleLocator:
    """Kaggle website locator."""

    kaggle_url = "https://www.kaggle.com/competitions"
    kaggle_signin_button = "//span[@class='sc-hJRrWL iwZBhE' and text()='Sign In']"
    kaggle_signin_with_email = "//span[text()='Sign in with Email']"
    kaggle_cookies = "//div[text()='OK, Got it.']"
    kaggle_user_email = "//input[@name='email']"
    kaggle_user_password = "//input[@name='password' and @type='password']"
    kaggle_signin_submit_button = "//button[span[text()='Sign In']]"
    kaggle_competitions = "//p[text()='Competitions']"
    competitions_your_work = "//span[text()='Your Work']"
    page_menu = '//button[@aria-label="Navigation menu"]'

    your_work_competition = "//input[@placeholder='Search Your Work']"
    your_work_search_bar = "//input[@placeholder='Search Your Work']"

    backpack_prediction_challenge = "//div[contains(text(),'Backpack Prediction Challenge')]"
    code_your_work = '//span[contains(text(),"Code")]'
    new_notebook = '//span[@class="sc-hJRrWL iwZBhE" and text()="New Notebook"]'

    kaggle_competition = "//span[@aria-label='Competitions']"
    kaggle_competition_your_work = "//span[@class='sc-hJRrWL iwZBhE' and text()='Your Work']"
    kaggle_your_profile = "//a[@class='sc-uYFMi jZWMzp' and text()='Your Profile']"
    competitions = "//a[span[contains(text(), 'Competitions (1)')]]"
    Data = "//span[text()='Data']"
    download_button = "//span[@aria-label='Download']"
    data_page = "//div[@data-testid='competition-detail-render-tid']"
    kaggle_blood_glucose_prediction_competition = (
        "//div[contains(text(), 'BrisT1D Blood Glucose Prediction Competition')]"
    )

    kaggle_submission = "//span[@class='sc-dprtRQ iNVFzN' and text()='Submissions']"
    submission_notebook = "//a[@class='sc-uYFMi jZWMzp' and text()='2.51_score_BrisT1D Blood Glucose - Version 1']"
    output = "//span[@class='sc-dprtRQ iNVFzN' and text()='Output']"

    download_submission_file = (
        "//span[@class='google-symbols notranslate MuiIcon-root MuiIcon-fontSizeMedium "
        "sc-FFETS bHohpu notranslate css-1jgtvd5' and text()='get_app']"
    )
