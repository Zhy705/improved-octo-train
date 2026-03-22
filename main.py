#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
自动化测试主入口文件
"""

import os
import sys
from utils.driver_factory import DriverFactory
from pages.login_page import LoginPage
from config.settings import Config


def run_single_test():
    """运行单个测试示例"""
    print("启动浏览器...")
    driver = DriverFactory.get_driver()

    try:
        print("初始化登录页面...")
        login_page = LoginPage(driver)

        print("导航到登录页面...")
        login_page.navigate_to_login()

        print("执行登录操作...")
        login_page.login("test_user", "test_password")

        print("检查登录结果...")
        if login_page.is_login_successful():
            print("✅ 登录成功！")
        else:
            print("❌ 登录失败！")

            # 获取错误信息
            error_msg = login_page.get_error_message()
            if error_msg:
                print(f"错误信息: {error_msg}")

        # 截图保存
        login_page.take_screenshot("login_result")

    except Exception as e:
        print(f"❌ 测试过程中发生错误: {str(e)}")
        login_page.take_screenshot("error_screenshot")

    finally:
        print("关闭浏览器...")
        driver.quit()


def run_pytest_tests():
    """运行 pytest 测试"""
    import subprocess

    print("运行 pytest 测试...")
    result = subprocess.run([
        sys.executable, "-m", "pytest",
        "tests/", "-v", "--tb=short"
    ], capture_output=True, text=True)

    print("Pytest 输出:")
    print(result.stdout)
    if result.stderr:
        print("错误输出:")
        print(result.stderr)

    return result.returncode


def main():
    """主函数"""
    print("=" * 50)
    print("自动化测试框架")
    print("=" * 50)

    # 检查配置
    print(f"基础URL: {Config.BASE_URL}")
    print(f"浏览器: {Config.BROWSER}")
    print(f"隐式等待: {Config.IMPLICIT_WAIT}秒")

    # 创建截图目录
    if not os.path.exists(Config.SCREENSHOT_PATH):
        os.makedirs(Config.SCREENSHOT_PATH)
        print(f"创建截图目录: {Config.SCREENSHOT_PATH}")

    print("\n选择运行模式:")
    print("1. 运行单个测试示例")
    print("2. 运行 pytest 测试套件")
    print("3. 两者都运行")

    choice = input("\n请输入选择 (1/2/3): ").strip()

    if choice == "1":
        run_single_test()
    elif choice == "2":
        return_code = run_pytest_tests()
        sys.exit(return_code)
    elif choice == "3":
        run_single_test()
        print("\n" + "=" * 50)
        return_code = run_pytest_tests()
        sys.exit(return_code)
    else:
        print("无效选择，运行单个测试示例...")
        run_single_test()


if __name__ == "__main__":
    main()