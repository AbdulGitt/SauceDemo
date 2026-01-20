import time
from selenium import webdriver
from pages.base_page import BasePage
from pages.login_page import LoginPage
from utilities.CustomLogger import LogGen
from utilities.readProperties import ReadConfig

class Test_Sauce:
    baseURL = ReadConfig.getApplicationURL()
    username = ReadConfig.getUsername()
    password = ReadConfig.getPassword()
    logger=LogGen.loggen()

    def test_homepage_001(self,setup):
        self.logger.info("********Browser Launch********")
        self.logger.info("********HomePage 001********")
        self.driver=setup
        self.driver.get(self.baseURL)
        self.driver.maximize_window()
        if self.driver.title=="Swag Labs":
            assert True
            self.driver.close()
            self.logger.info("********HomePage verified successfully ********")
        else:
            self.driver.get_screenshot_as_file(".\\Screenshot\\test_homepage_001.png")
            self.driver.close()
            self.logger.error("********HomePage Test Case Failed********")
            assert False


    def test_loginpage_002(self,setup):
        self.logger.info("********Browser Launch********")
        self.logger.info("********LoginPage 002********")
        self.driver = setup
        self.driver.get(self.baseURL)
        login=LoginPage(self.driver)
        login.login(self.username,self.password)
        if self.driver.current_url.__contains__("inventory"):
            assert True
            self.driver.close()
            self.logger.info("********LoginPage verified successfully ********")
        else:
            self.driver.get_screenshot_as_file(".\\Screenshot\\test_loginpage_002.png")
            self.driver.close()
            self.logger.error("********LoginPage Test Case Failed ********")
            assert False

        time.sleep(5)













