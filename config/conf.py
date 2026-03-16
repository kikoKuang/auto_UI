#将项目的路径打印出来，就算换电脑这个项目也是正确路径
import os

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
LOG_DIR = os.path.join(BASE_DIR, "log") #拼接log
ALLURE_IMG_DIR = os.path.join(LOG_DIR, "image_allure")  # allure报告截图目录
if __name__ == '__main__':
    print(BASE_DIR)
    print(LOG_DIR)
    print(ALLURE_IMG_DIR)
