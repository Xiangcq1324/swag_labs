#存放测试所需最基本的方法
from selenium.webdriver.support.wait import WebDriverWait
import time


class Base:
    def __init__(self,driver):
        self.driver = driver

    #查找元素方法
    def base_find_element(self,loc,tim=12,poll=0.5):
        return (WebDriverWait(self.driver,timeout=tim,poll_frequency=poll).
                until(lambda x: x.find_element(*loc)))

    #点击方法
    def base_click_button(self,loc):
        self.base_find_element(loc).click()

    #输入方法
    def base_input(self,loc,value):
        em = self.base_find_element(loc)
        em.clear()
        em.send_keys(value)

    #获取文本内容
    def base_get_info(self,loc):
        return self.base_find_element(loc).text

    #回退一步
    def base_back(self):
        self.driver.back()

    #前进一步
    def base_forward(self):
        self.driver.forward()

    #刷新网页
    def base_refresh(self):
        self.driver.refresh()

    #获取url
    def base_get_url(self):
        return self.driver.current_url

    #截图方法
    def base_get_image(self):
        self.driver.get_screenshot_as_file("../image/%s.png"%time.strftime("%Y-%m-%d_%H-%M-%S"))