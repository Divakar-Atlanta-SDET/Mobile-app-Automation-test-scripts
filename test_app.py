from appium import webdriver
from selenium.webdriver.common.by import By
import time


desired_caps = {
    "platformName": "Android",
    "platformVersion": "14",  
    "deviceName": "139408494700075",  
    "automationName": "UiAutomator2",
    "app": "C:\\Users\\Admin\\Downloads\\app-release.apk",  
    "appium:ensureWebviewsHavePages": True,
    "appium:nativeWebScreenshot": True,
    "appium:newCommandTimeout": 3600,
    "appium:connectHardwareKeyboard": True
}


driver = webdriver.Remote("http://127.0.0.1:4723", desired_caps)


time.sleep(5)
try:
    login_btn = driver.find_element(By.XPATH, "//*[@text='Login']")
    login_btn.click()
    print("Login button clicked successfully")
except:
    print("Login button not found")

# Quit driver
driver.quit()
