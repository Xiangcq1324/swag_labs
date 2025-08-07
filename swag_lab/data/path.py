from selenium.webdriver.common.by import By
"""
    各种url
"""
#登录的url，浏览器打开的url
base_url = "https://www.saucedemo.com/"
#登录成功后的url
join_url = "inventory.html"


"""
    元素定位
"""
#用户名
login_username = By.CSS_SELECTOR,"input#user-name.input_error.form_input"
#密码
login_password = By.CSS_SELECTOR,"input#password.input_error.form_input"
#登录按钮
login_btn = By.CSS_SELECTOR,"input#login-button.submit-button.btn_action"
#错误框按钮
err_info = By.CSS_SELECTOR,".error-button"
#添加购物车按钮
add_cart_but_01 = By.XPATH,"//*[@id='add-to-cart-sauce-labs-backpack']"
add_cart_but_02 = By.XPATH,"//*[@id='add-to-cart-sauce-labs-bike-light']"
add_cart_but_03 = By.XPATH,"//*[@id='add-to-cart-sauce-labs-bolt-t-shirt']"
#购物车按钮
cart_but = By.CSS_SELECTOR,".shopping_cart_link"
#结算按钮
checkout = By.CSS_SELECTOR,"#checkout"
#输入firstname
first_name = By.CSS_SELECTOR,"#first-name"
#输入lastname
last_name = By.CSS_SELECTOR,"#last-name"
#输入postal-code
postal_code = By.CSS_SELECTOR,"#postal-code"
#continue
cont = By.CSS_SELECTOR,"#continue"
#finish
finish = By.CSS_SELECTOR,"#finish"
#backhome
back_home = By.CSS_SELECTOR,"#back-to-products"
#菜单
back_login = By.CSS_SELECTOR,"#react-burger-menu-btn"
#退出登录
log_out = By.CSS_SELECTOR,"#logout_sidebar_link"