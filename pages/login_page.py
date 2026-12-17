# login_page.py
from selenium.common import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from lib.base_page import BasePage
from cfg import *


class LoginPage(BasePage):
    def login(self, username, password):
        # 调用WebDriver 对象的get方法 可以让浏览器打开指定网址
        self.wd.get(SMP_URL_LOGIN)
        if username is not None:
            self.input_text('//input[@id="username"]', username)
        if password is not None:
            self.input_text('//input[@id="password"]', password)
        self.click_elem('//button[@id="loginBtn"]')

    def is_login_success(self, timeout=5):
        try:
            WebDriverWait(self.wd, timeout).until(EC.presence_of_element_located((By.TAG_NAME, 'nav')))
            return True
        except TimeoutException:
            return False

    def get_alert_text(self):
        return self.get_alert().text