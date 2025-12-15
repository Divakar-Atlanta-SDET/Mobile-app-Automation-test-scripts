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
    "appPackage": "com.vivo.calculator",
    "appActivity":"com.vivo.calculator.Calculator", 
    "appium:ensureWebviewsHavePages": True,
    "appium:nativeWebScreenshot": True,
    "appium:newCommandTimeout": 3600,
    "appium:connectHardwareKeyboard": True
})


driver = webdriver.Remote("http://127.0.0.1:4723", options=options)
# Addition
seven = driver.find_element(By.ID,"com.vivo.calculator:id/digit_7")
seven.click()

plus = driver.find_element(By.ID,"com.vivo.calculator:id/op_add")
plus.click()

one = driver.find_element(By.ID,"com.vivo.calculator:id/digit_1")
one.click()
three = driver.find_element(By.ID,"com.vivo.calculator:id/digit_3")
three.click()

# equal = driver.find_element(By.ID,"com.vivo.calculator:id/eq")
# equal.click()

result = driver.find_element(By.ID,"com.vivo.calculator:id/result").text
print(result)

if int(result) == 20:
    print("Test Passed")
else:
    print("Test Failed")

clear = driver.find_element(By.ID,"com.vivo.calculator:id/clr")
clear.click()

# Subtraction 
one = driver.find_element(By.ID,"com.vivo.calculator:id/digit_1")
one.click()
zero = driver.find_element(By.ID,"com.vivo.calculator:id/digit_0")
zero.click()
zero.click()

Subtract = driver.find_element(By.ID,"com.vivo.calculator:id/op_sub")
Subtract.click()

two = driver.find_element(By.ID,"com.vivo.calculator:id/digit_2")
two.click()

five = driver.find_element(By.ID,"com.vivo.calculator:id/digit_5")
five.click()

result = driver.find_element(By.ID,"com.vivo.calculator:id/result").text
print(result)

if int(result) == 75:
    print("Test Passed")
else:
    print("Test Failed")

driver.quit()