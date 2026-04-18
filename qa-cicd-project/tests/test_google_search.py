import unittest

from selenium import webdriver
from selenium.common.exceptions import TimeoutException
from selenium.webdriver import ChromeOptions
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service


class GoogleSearchTest(unittest.TestCase):
    """
    Simple end-to-end UI check using Selenium + headless Chrome.
    """

    def setUp(self) -> None:
        options = ChromeOptions()

        # Headless mode for CI (and faster local runs)
        options.add_argument("--headless=new")
        options.add_argument("--window-size=1920,1080")

        # These flags improve stability inside CI containers/runners
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--disable-gpu")

        # webdriver-manager downloads a compatible ChromeDriver at runtime
        service = Service(ChromeDriverManager().install())
        self.driver = webdriver.Chrome(service=service, options=options)
        self.wait = WebDriverWait(self.driver, 15)

    def tearDown(self) -> None:
        if getattr(self, "driver", None):
            self.driver.quit()

    def _accept_google_consent_if_present(self) -> None:
        """
        Google sometimes shows a consent dialog depending on region.
        We try a few common buttons and continue if none exist.
        """
        candidates = [
            (By.XPATH, "//button//div[normalize-space()='Accept all']"),
            (By.XPATH, "//button[normalize-space()='Accept all']"),
            (By.XPATH, "//button//div[normalize-space()='I agree']"),
            (By.XPATH, "//button[normalize-space()='I agree']"),
        ]

        for by, locator in candidates:
            try:
                btn = WebDriverWait(self.driver, 3).until(EC.element_to_be_clickable((by, locator)))
                btn.click()
                return
            except TimeoutException:
                continue

    def test_google_search_shows_results(self) -> None:
        self.driver.get("https://www.google.com")
        self._accept_google_consent_if_present()

        # Google's search box is usually "q"
        search = self.wait.until(EC.presence_of_element_located((By.NAME, "q")))
        search.clear()
        search.send_keys("Selenium Python")
        search.send_keys(Keys.ENTER)

        # Wait for results to appear.
        # Either the results container or at least one result link should show up.
        self.wait.until(
            EC.any_of(
                EC.presence_of_element_located((By.ID, "search")),
                EC.presence_of_element_located((By.CSS_SELECTOR, "a h3")),
            )
        )

        # Assert we have at least one visible result title.
        titles = self.driver.find_elements(By.CSS_SELECTOR, "a h3")
        visible_titles = [t for t in titles if t.is_displayed() and t.text.strip()]
        self.assertGreater(len(visible_titles), 0, "Expected at least one visible search result title.")


if __name__ == "__main__":
    unittest.main()

