import logging.handlers
import time
class GetLogger:
    logger = None
    @classmethod
    def get_logger(cls):
        #如果是空
        if cls.logger is None:
            #获取日志器
            cls.logger = logging.getLogger('logger')
            #设置日志器级别
            cls.logger.setLevel(logging.INFO)
            #获取处理器（控制台）
            sh = logging.StreamHandler()
            #获取处理器（文件/以时间分割）
            log_name = time.strftime("%Y%m%d-%H%M%S")
            th = logging.handlers.TimedRotatingFileHandler(filename=f'../log/{log_name}.log',
                                                           when='midnight',
                                                           interval=1,
                                                           backupCount=30,
                                                           encoding='utf-8'
                                                           )
            #设置处理器级别,只有INFO级别才写入文件
            th.setLevel(logging.INFO)
            #设置  格式器
            fmt = "%(asctime)s %(levelname)s [%(name)s] [%(filename)s %(funcName)s:%(lineno)d] - %(message)s"
            fm = logging.Formatter(fmt)
            #将格式器添加到处理器（控制台）
            sh.setFormatter(fm)
            #将格式器添加到处理器（文件）
            th.setFormatter(fm)

            #将处理器添加到日志器
            cls.logger.addHandler(sh)
            cls.logger.addHandler(th)
        return cls.logger

if __name__ == '__main__':
    logger = GetLogger().get_logger()
    logger.error('error')