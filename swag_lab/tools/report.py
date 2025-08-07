import unittest
import time
from tools.HTMLTestRunner import HTMLTestRunner
from scripts.test_login import TestLogin

class GetReport(unittest.TestCase):
    suite = unittest.TestLoader().loadTestsFromTestCase(TestLogin)
#html报告
# stream=sys.stdout      必填         测试报告的文件对现象（open）,使用wb去打开,不用加encoding=utf-8
# verbosity=1            可选         报告详细程度，1是简略，2为详细
# title=None             可选         标题
# description=None       可选         描述详细，python版本，pycharm版本等

    report_dir = "../report/%s.html"%(time.strftime("%Y_%m_%d %H_%M_%S"))
    with open(report_dir,"wb") as f:
        runner = HTMLTestRunner(stream=f,
                                verbosity=2,
                                title='测试报告',
                                description='python3.1.13')
        runner.run(suite)
