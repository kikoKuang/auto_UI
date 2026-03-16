from time import sleep
from selenium import webdriver
import pytest
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

# 指定 ChromeDriver 的路径 (Windows举例)
service = Service(r"C:\Users\katch522\OneDrive\桌面\chromedriver.exe")
class TestLogin:
    def setup_class(self): #类级别的前置化
        self.driver = webdriver.Chrome(service=service)
        self.driver.get('http://127.0.0.1:8000/')
        self.driver.maximize_window()
        self.driver.implicitly_wait(10)  # 打开需要一定时间加载,隐式等待,全局

    def teardown_class(self):
        self.driver.quit()#后置浏览器关闭

    @pytest.mark.parametrize('username, password, result', [
        ('test1','test1','欢迎您：test1 | 退出'),
        ('bucunzai','test1','用户名错误'),
        ('test1','mimacuowu','密码错误')
    ],ids=(
        'test_shopping_mall_001',
        'test_shopping_mall_002',
        'test_shopping_mall_003'
    ) )#列表里面元组
    def test_shopping_mall(self,username, password, result):
        # 快速格式化 ctrl alt l
        # sleep(3)  # 固定等待
        # driver.find_elements(By.XPATH)#加s查找列表
        self.driver.get('http://127.0.0.1:8000/')
        self.driver.find_element(By.XPATH,"//a[contains(text(),'登录')]").click()
        self.driver.find_element(By.XPATH, "//input[@placeholder='请输入用户名']").send_keys(username)
        self.driver.find_element(By.XPATH, "//input[@placeholder='请输入密码']").send_keys(password)
        self.driver.find_element(By.XPATH, "//input[@value='登录']").click() #ctrl + d选中行复制
        sleep(2)
        if '欢迎您' in result:
            text = self.driver.find_element(By.XPATH, "//div[@class='login_btn fl']").text
            assert text == result
            self.driver.find_element(By.XPATH, "//a[contains(text(),'退出')]").click()

        elif '用户名' in result:
            text = self.driver.find_element(By.XPATH, "//div[@class='user_error']").text
            assert text == result
        else:
            text = self.driver.find_element(By.XPATH, "//div[@class='pwd_error']").text
            assert text == result




