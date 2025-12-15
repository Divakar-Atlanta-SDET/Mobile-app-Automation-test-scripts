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
    "appPackage": "com.google.android.dialer",
    "appActivity":"com.android.dialer.DialtactsActivity", 
    "appium:ensureWebviewsHavePages": True,
    "appium:nativeWebScreenshot": True,
    "appium:newCommandTimeout": 3600,
    "appium:connectHardwareKeyboard": True
})


driver = webdriver.Remote("http://127.0.0.1:4723", options=options)
time.sleep(5)
driver.find_element(By.ID,"com.google.android.dialer:id/primary_action_button").click()

time.sleep(2)

driver.find_element(By.ID,"com.google.android.dialer:id/nine").click() #9
driver.find_element(By.ID,"com.google.android.dialer:id/nine").click() #9
driver.find_element(By.ID,"com.google.android.dialer:id/seven").click() #7
driver.find_element(By.ID,"com.google.android.dialer:id/one").click() #1
driver.find_element(By.ID,"com.google.android.dialer:id/eight").click() #8
driver.find_element(By.ID,"com.google.android.dialer:id/two").click() #2
driver.find_element(By.ID,"com.google.android.dialer:id/five").click() #5
driver.find_element(By.ID,"com.google.android.dialer:id/four").click() #4
driver.find_element(By.ID,"com.google.android.dialer:id/zero").click() #0
driver.find_element(By.ID,"com.google.android.dialer:id/eight").click() #8

time.sleep(2)

driver.find_element(By.ID,"com.google.android.dialer:id/dialpad_voice_call_button").click()

driver.quit()