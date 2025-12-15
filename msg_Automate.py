from appium import webdriver
from appium.options.android import UiAutomator2Options
from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains
import time

# Capabilities
options = UiAutomator2Options().load_capabilities({
    "platformName": "Android",
    "platformVersion": "14",   
    "deviceName": "139408494700075",  
    "automationName": "UiAutomator2",
    "appPackage": "com.google.android.apps.messaging",
    "appActivity":"com.google.android.apps.messaging.main.MainActivity", 
    "appium:ensureWebviewsHavePages": True,
    "appium:nativeWebScreenshot": True,
    "appium:newCommandTimeout": 3600,
    "appium:connectHardwareKeyboard": True
})


driver = webdriver.Remote("http://127.0.0.1:4723", options=options)

time.sleep(2)
driver.find_element(By.ID,"com.google.android.apps.messaging:id/start_chat_fab").click()