import pytest
from utils.driver_factory import DriverFactory
from pages.login_page import LoginPage
from config.settings import Config


class TestLogin:
    def setup_method(self):
        """每个测试方法执行前的设置"""
        self.driver = DriverFactory.get_driver()
        self.login_page = LoginPage(self.driver)

    def teardown_method(self):
        """每个测试方法执行后的清理"""
        self.driver.quit()

    def test_valid_login(self):
        """测试有效凭据登录"""
        # 导航到登录页面
        self.login_page.navigate_to_login()

        # 执行登录
        self.login_page.login("valid_user", "valid_password")

        # 验证登录成功
        assert self.login_page.is_login_successful(), "登录应该成功"

    def test_invalid_login(self):
        """测试无效凭据登录"""
        # 导航到登录页面
        self.login_page.navigate_to_login()

        # 使用无效凭据登录
        self.login_page.login("invalid_user", "wrong_password")

        # 验证错误消息出现
        error_message = self.login_page.get_error_message()
        assert error_message != "", "应该显示错误消息"
        assert "invalid" in error_message.lower() or "error" in error_message.lower()

    def test_empty_credentials(self):
        """测试空凭据登录"""
        # 导航到登录页面
        self.login_page.navigate_to_login()

        # 点击登录按钮（不输入任何内容）
        self.login_page.click_login_button()

        # 验证错误消息
        error_message = self.login_page.get_error_message()
        assert error_message != "", "应该显示错误消息"

    def test_username_field_enabled(self):
        """测试用户名字段是否启用"""
        self.login_page.navigate_to_login()
        assert self.login_page.is_username_field_enabled(), "用户名字段应该启用"

    def test_password_field_enabled(self):
        """测试密码字段是否启用"""
        self.login_page.navigate_to_login()
        assert self.login_page.is_password_field_enabled(), "密码字段应该启用"

    def test_forgot_password_link(self):
        """测试忘记密码链接功能"""
        self.login_page.navigate_to_login()

        # 记录当前URL
        original_url = self.login_page.get_current_url()

        # 点击忘记密码链接
        self.login_page.click_forgot_password()

        # 验证页面跳转
        new_url = self.login_page.get_current_url()
        assert new_url != original_url, "应该跳转到忘记密码页面"

    @pytest.mark.parametrize("username,password", [
        ("", "password"),
        ("username", ""),
        ("", ""),
        (" ", "password"),
        ("username", " "),
    ])
    def test_login_with_empty_fields(self, username, password):
        """参数化测试：测试各种空字段组合"""
        self.login_page.navigate_to_login()
        self.login_page.login(username, password)

        error_message = self.login_page.get_error_message()
        assert error_message != "", f"空字段组合 ({username}, {password}) 应该显示错误消息"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])