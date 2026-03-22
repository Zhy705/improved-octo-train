from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.common.exceptions import TimeoutException
from config.settings import Config
import os


class BasePage:
    def __init__(self, driver):
        """
        初始化基础页面类

        Args:
            driver: WebDriver 实例
        """
        self.driver = driver
        self.wait = WebDriverWait(self.driver, Config.EXPLICIT_WAIT)
        self.driver.implicitly_wait(Config.IMPLICIT_WAIT)

    def find_element(self, locator):
        """
        查找单个元素

        Args:
            locator: (By, value) 元组

        Returns:
            WebElement: 找到的元素
        """
        return self.driver.find_element(*locator)

    def find_elements(self, locator):
        """
        查找多个元素

        Args:
            locator: (By, value) 元组

        Returns:
            list: 元素列表
        """
        return self.driver.find_elements(*locator)

    def click_element(self, locator):
        """
        点击元素

        Args:
            locator: (By, value) 元组
        """
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()

    def send_keys(self, locator, text):
        """
        向元素发送文本

        Args:
            locator: (By, value) 元组
            text (str): 要发送的文本
        """
        element = self.wait.until(EC.presence_of_element_located(locator))
        element.clear()
        element.send_keys(text)

    def get_text(self, locator):
        """
        获取元素文本

        Args:
            locator: (By, value) 元组

        Returns:
            str: 元素文本
        """
        element = self.wait.until(EC.presence_of_element_located(locator))
        return element.text

    def is_element_present(self, locator, timeout=5):
        """
        检查元素是否存在

        Args:
            locator: (By, value) 元组
            timeout (int): 超时时间

        Returns:
            bool: 元素是否存在
        """
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False

    def take_screenshot(self, name):
        """
        截图保存

        Args:
            name (str): 截图文件名
        """
        if not os.path.exists(Config.SCREENSHOT_PATH):
            os.makedirs(Config.SCREENSHOT_PATH)

        screenshot_path = os.path.join(Config.SCREENSHOT_PATH, f"{name}.png")
        self.driver.save_screenshot(screenshot_path)

    def wait_for_page_load(self):
        """
        等待页面加载完成
        """
        self.wait.until(
            lambda driver: driver.execute_script("return document.readyState") == "complete"
        )

    def go_back(self):
        """返回上一页"""
        self.driver.back()

    def refresh(self):
        """刷新页面"""
        self.driver.refresh()

    def get_current_url(self):
        """获取当前页面URL"""
        return self.driver.current_url