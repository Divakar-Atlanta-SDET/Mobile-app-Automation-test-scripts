from appium import webdriver
from appium.webdriver.common.appiumby import AppiumBy
from appium.options.android import UiAutomator2Options
from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import NoSuchElementException, TimeoutException
from selenium.webdriver.support import expected_conditions as EC
import time

# This script creates/edit/delete all sensors in mobile app good Luck!!


# Capabilities
options = UiAutomator2Options().load_capabilities({
    "platformName": "Android",
    "platformVersion": "14",   
    "deviceName": "139408494700075",  
    "automationName": "UiAutomator2",
    "appPackage": "com.trackofynew.trackofy2", # Change it if testing a beta/final build
    "appActivity":"com.trackofynew.trackofy2.MainActivity", # Change it if testing a beta/final build
    "appium:ensureWebviewsHavePages": True,
    "appium:nativeWebScreenshot": True,
    "appium:newCommandTimeout": 3600,
    "appium:connectHardwareKeyboard": True
})

driver = webdriver.Remote("http://127.0.0.1:4723", options=options)
time.sleep(2)

wait = WebDriverWait(driver,15)

# ======== #
# Login
# ======== #
time.sleep(3)
username = driver.find_element(By.XPATH,'//android.widget.ScrollView/android.widget.EditText[1]')
username.click()
username.send_keys("tarun_01")
time.sleep(1)

password = driver.find_element(By.XPATH,'//android.widget.ScrollView/android.widget.EditText[2]')
password.click()
password.send_keys("54321")
time.sleep(2)
driver.find_element(By.XPATH,'//android.widget.Button[@content-desc="LOGIN"]').click()
time.sleep(5)
side_menu = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.ImageView").instance(0)')))
side_menu.click()

vehicle_settings = wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Vehicle\nMonitor, control, and manage your entire vehicle fleet here.')))
vehicle_settings.click()
time.sleep(3)
settings = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.view.View").instance(11)')))
settings.click()
services = wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Services')))
services.click()
# ========== #
# Pollution 
# ========== #

pollution_tab = wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Pollution')))
pollution_tab.click()
time.sleep(2)
add_pollution = wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Pollution History\nAdd Pollution')))
add_pollution.click()