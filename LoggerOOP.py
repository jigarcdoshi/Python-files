from abc import ABC, abstractmethod
from enum import Enum

class LoggerError(Exception):
    pass 

class Logger(ABC):
    def __init__(self):
        self.next_logger = None

    def set_next(self, logger):
        self.next_logger = logger

    @abstractmethod
    def log(self,level, message):
        pass 

class InfoLogger(Logger):
    def log(self, level, message):
        if level == "INFO":
            print(f"Info Logger : {message}")
        else:
            print("passing to warn")
            self.next_logger.log(level, message)

class WarnLogger(Logger):
    def log(self, level, message):
        if level == "WARN":
            print(f"Warn Logger: {message}")
        else:
            print("passing to error")
            self.next_logger.log(level, message)
        
class ErrorLogger(Logger):
    def log(self, level, message):
        if level == "ERROR":
            print(f"Error Logger : {message}")
        else:
            raise LoggerError("Incorrect log level")


def main(level, message):

    info = InfoLogger()
    warn = WarnLogger()
    err = ErrorLogger()

    info.set_next(warn)
    warn.set_next(err)

    info.log(level, message)

    # log_registry = {
    #     "INFO": InfoLogger,
    #     "WARN": WarnLogger,
    #     "ERROR": ErrorLogger
    # } 

    # log_class = log_registry[logType]
    # log_instance = log_class()
    # log_instance.log(message)


if __name__ == "__main__":
    main("INFO", "Hi this is info log")
    main("WARN", "Hi this is warn log")
    main("ERROR", "Hi this is error log")
    # main("XXX", "Hi this is xxx log")
        