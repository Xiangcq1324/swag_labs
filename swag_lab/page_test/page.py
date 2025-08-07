#页面层
from base.base import Base
from time import sleep
from data import path
from tools.get_logger import GetLogger

logger = GetLogger.get_logger()

class Page(Base):


    #输入用户名封装
    def page_insert_username(self,value):
        logger.info('输入用户名')
        self.base_input(path.login_username,value)

    #输入密码
    def page_insert_password(self,value):
        logger.info('输入密码')
        self.base_input(path.login_password,value)

    #点击登录按钮
    def page_click_login_but(self):
        logger.info('点击了登录按钮')
        self.base_click_button(path.login_btn)

    #点击购物车
    def page_click_cart(self):
        logger.info('点击了购物车按钮')
        self.base_click_button(path.cart_but)

    #点击结算
    def page_click_checkout(self):
        logger.info('点击了结算按钮')
        self.base_click_button(path.checkout)

    #输入firstname
    def page_insert_firstname(self,value):
        logger.info('输入了firstname')
        self.base_input(path.first_name,value)

    #输入lastname
    def page_insert_lastname(self,value):
        logger.info('输入了lastname')
        self.base_input(path.last_name,value)

    #输入postalcode
    def page_insert_postalcode(self,value):
        logger.info('输入了postalcode')
        self.base_input(path.postal_code,value)

    #点击continue
    def page_click_continue(self):
        logger.info('点击了继续按钮')
        self.base_click_button(path.cont)

    #点击finish
    def page_click_finish(self):
        logger.info('点击了finish按钮')
        self.base_click_button(path.finish)

    #点击back_home
    def page_click_back_home(self):
        logger.info('点击了会主页按钮')
        self.base_click_button(path.back_home)

    #点击菜单
    def page_click_back_login(self):
        logger.info('点击了菜单')
        self.base_click_button(path.back_login)

    #点击退出登录
    def page_click_log_out(self):
        logger.info('点击了退出登录')
        self.base_click_button(path.log_out)

    #获得错误信息
    def page_get_info(self):
        return self.base_get_info(path.err_info)



    #登录功能封装
    def page_login(self,username,password):
        self.page_insert_username(username)
        self.page_insert_password(password)
        self.page_click_login_but()

    #购物功能封装
    def page_shop(self):
        #登录
        self.page_insert_username("standard_user")
        self.page_insert_password("secret_sauce")
        self.page_click_login_but()
        #点击加入购物车
        self.base_click_button(path.add_cart_but_01)
        self.base_click_button(path.add_cart_but_02)
        self.base_click_button(path.add_cart_but_03)
        #点击购物车
        self.page_click_cart()
        #点击去结算
        self.page_click_checkout()
        #输入三要素
        self.page_insert_firstname("standard_user")
        self.page_insert_lastname("secret_sauce")
        self.page_insert_postalcode("standard_postalcode")
        #点击继续
        self.page_click_continue()
        #点击完成
        self.page_click_finish()
        #点击回到主页面
        self.page_click_back_home()
        #点击菜单
        self.page_click_back_login()
        #点击退出登录
        self.page_click_log_out()


