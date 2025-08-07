import unittest
from time import sleep
from data import path
from page_test.page import Page
from tools.json_read import json_read
from parameterized import parameterized
from base.get_driver import GetDriver
from tools.get_logger import GetLogger

logger = GetLogger().get_logger()

class TestLogin(unittest.TestCase):

    driver = None

    @classmethod
    def setUpClass(cls):
        logger.info('初始化中')
        cls.driver = GetDriver().get_driver()
        cls.login = Page(cls.driver)

    @classmethod
    def tearDownClass(cls):
        logger.info('结束')
        GetDriver.quit_driver()

    @parameterized.expand(json_read("../data/login_data.json"))
    def test_login(self,username,password,success):
        #如果是登陆页面的状态
        if success == "True":
            try:
                #登录
                self.login.page_login(username,password)
                #断言登录成功后的url
                self.assertIn(path.join_url, self.login.base_get_url())
                #断言之后返回上一步操作,退出登陆状态方便继续测试
                self.login.base_back()
            except AssertionError:
                #断言未通过就截图，抛出异常
                self.login.base_get_image()
                raise
        #如果是登录失败的状态
        elif success == "False":
            try:
                self.login.page_login(username,password)
                #断言登陆失败的url
                self.assertIn(path.base_url, self.login.base_get_url())
            except AssertionError:
                #断言不通过就截图，抛出异常
                self.login.base_get_image()
                raise

    #模拟购物流程
    def test_add_to_cart(self):
        self.login.page_shop()
        sleep(1)




