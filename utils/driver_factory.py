from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.edge.service import Service as EdgeService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from webdriver_manager.microsoft import EdgeChromiumDriverManager
from config.settings import Config


class DriverFactory:
    @staticmethod
    def get_driver(browser_name=Config.BROWSER):
        """
        根据浏览器名称创建 WebDriver 实例

        Args:
            browser_name (str): 浏览器名称

        Returns:
            WebDriver: 浏览器驱动实例
        """
        if browser_name.lower() == "chrome":
            service = Service(ChromeDriverManager().install())
            options = webdriver.ChromeOptions()
            options.add_argument("--start-maximized")
            options.add_argument("--no-sandbox")
            options.add_argument("--disable-dev-shm-usage")
            return webdriver.Chrome(service=service, options=options)

        elif browser_name.lower() == "firefox":
            service = Service(GeckoDriverManager().install())
            options = webdriver.FirefoxOptions()
            options.add_argument("--headless")  # 可选：无头模式
            return webdriver.Firefox(service=service, options=options)

        elif browser_name.lower() == "edge":
            service = Service(EdgeChromiumDriverManager().install())
            options = webdriver.EdgeOptions()
            options.add_argument("--start-maximized")
            return webdriver.Edge(service=service, options=options)

        else:
            raise ValueError(f"不支持的浏览器: {browser_name}")