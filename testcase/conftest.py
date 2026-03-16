#conftest固定名字，不用导入，直接将函数名贴到要用的函数里面就行就行
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service

from common.log import log


@pytest.fixture(scope='class') #写个夹具 ？
def login():
    service = Service(r"C:\Users\katch522\OneDrive\桌面\chromedriver.exe")
    driver = webdriver.Chrome(service=service)
    log.debug('打开浏览器')
    driver.get('http://127.0.0.1:8000/')
    driver.maximize_window()
    log.debug('最大化窗口')
    driver.implicitly_wait(10)  # 打开需要一定时间加载,隐式等待,全局
    yield driver #yield相当于返回 ？
    driver.quit()#后置浏览器关闭
    log.debug('关闭浏览器')