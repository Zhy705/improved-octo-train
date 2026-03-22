from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class LoginPage(BasePage):
    # 页面元素定位器
    USERNAME_INPUT = (By.ID, "username")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR_MESSAGE = (By.CLASS_NAME, "error-message")
    FORGOT_PASSWORD_LINK = (By.LINK_TEXT, "Forgot Password?")

    def __init__(self, driver):
        """
        初始化登录页面

        Args:
            driver: WebDriver 实例
        """
        super().__init__(driver)
        self.url = "/login"  # 登录页面的相对路径

    def navigate_to_login(self):
        """导航到登录页面"""
        from config.settings import Config
        full_url = Config.BASE_URL + self.url
        self.driver.get(full_url)
        self.wait_for_page_load()

    def enter_username(self, username):
        """
        输入用户名

        Args:
            username (str): 用户名
        """
        self.send_keys(self.USERNAME_INPUT, username)

    def enter_password(self, password):
        """
        输入密码

        Args:
            password (str): 密码
        """
        self.send_keys(self.PASSWORD_INPUT, password)

    def click_login_button(self):
        """点击登录按钮"""
        self.click_element(self.LOGIN_BUTTON)

    def login(self, username, password):
        """
        执行登录操作

        Args:
            username (str): 用户名
            password (str): 密码
        """
        self.enter_username(username)
        self.enter_password(password)
        self.click_login_button()

    def get_error_message(self):
        """
        获取错误消息

        Returns:
            str: 错误消息文本
        """
        if self.is_element_present(self.ERROR_MESSAGE, timeout=3):
            return self.get_text(self.ERROR_MESSAGE)
        return ""

    def is_login_successful(self):
        """
        检查是否登录成功
        根据登录成功后的页面特征来判断

        Returns:
            bool: 是否登录成功
        """
        # 示例：检查是否存在登出按钮或其他登录后的元素
        # logout_button = (By.ID, "logout-button")
        # return self.is_element_present(logout_button, timeout=5)

        # 或者检查URL变化
        current_url = self.get_current_url()
        # 假设登录成功后会跳转到 dashboard
        return "/dashboard" in current_url or "/home" in current_url

    def click_forgot_password(self):
        """点击忘记密码链接"""
        self.click_element(self.FORGOT_PASSWORD_LINK)

    def is_username_field_enabled(self):
        """检查用户名输入框是否启用"""
        element = self.find_element(self.USERNAME_INPUT)
        return element.is_enabled()

    def is_password_field_enabled(self):
        """检查密码输入框是否启用"""
        element = self.find_element(self.PASSWORD_INPUT)
        return element.is_enabled()