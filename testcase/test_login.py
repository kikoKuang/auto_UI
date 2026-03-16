#找不到conftest就放到testcase下,同级目录下 or from conftest import login
from time import sleep
import pytest
from selenium.webdriver.common.by import By

from testcase.settings import ENV


class TestLogin:

    @pytest.mark.parametrize('username, password, result', [
        ('test1','test1','欢迎您：test1 | 退出'),
        ('bucunzai','test1','用户名错误'),
        ('test1','mimacuowu','密码错误')
    ],ids=(
        'test_shopping_mall_001',
        'test_shopping_mall_002',
        'test_shopping_mall_003'
    ) )#列表里面元组
    def test_shopping_mall(self,username, password, result,login):
        # 快速格式化 ctrl alt l
        # sleep(3)  # 固定等待
        # driver.find_elements(By.XPATH)#加s查找列表
        driver = login
        driver.get(ENV.url)
        driver.find_element(By.XPATH,"//a[contains(text(),'登录')]").click()
        driver.find_element(By.XPATH, "//input[@placeholder='请输入用户名']").send_keys(username)
        driver.find_element(By.XPATH, "//input[@placeholder='请输入密码']").send_keys(password)
        driver.find_element(By.XPATH, "//input[@value='登录']").click() #ctrl + d选中行复制
        sleep(2)
        if '欢迎您' in result:
            text = driver.find_element(By.XPATH, "//div[@class='login_btn fl']").text
            assert text == result
            driver.find_element(By.XPATH, "//a[contains(text(),'退出')]").click()

        elif '用户名' in result:
            text = driver.find_element(By.XPATH, "//div[@class='user_error']").text
            assert text == result
        else:
            text = driver.find_element(By.XPATH, "//div[@class='pwd_error']").text
            assert text == result




