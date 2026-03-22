class Config:
    # 浏览器设置
    BROWSER = "chrome"  # chrome, firefox, edge

    # URL 设置
    BASE_URL = "https://practicetestautomation.com/practice-test-login/"  # 测试网站URL

    # 等待时间设置
    IMPLICIT_WAIT = 4   # 隐式等待
    EXPLICIT_WAIT = 8   # 显式等待

    # 页面元素超时设置
    PAGE_LOAD_TIMEOUT = 15

    # 截图保存路径
    SCREENSHOT_PATH = "./screenshots/"

    # 日志设置
    LOG_LEVEL = "INFO"
    LOG_FILE = "./logs/test.log"