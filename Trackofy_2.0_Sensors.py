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

# login 
# driver.find_element(By.ID,"com.android.permissioncontroller:id/permission_allow_button").click()
# time.sleep(5)
# username_filled = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().text("Prabir_5176")')))
# username_filled.click()
# username_filled.clear()
username = driver.find_element(By.XPATH,'//android.widget.ScrollView/android.widget.EditText[1]')
username.click()
username.send_keys("tarun_01")
time.sleep(1)
# password_filled = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().text("••••••")')))
# password_filled.click()
# password_filled.clear()
password = driver.find_element(By.XPATH,'//android.widget.ScrollView/android.widget.EditText[2]')
password.click()
password.send_keys("54321")
time.sleep(2)
driver.find_element(By.XPATH,'//android.widget.Button[@content-desc="LOGIN"]').click()
# Settings Tab 
time.sleep(5)
driver.find_element(By.XPATH,'//android.widget.ImageView[@content-desc="Setting"]').click()
# =============
# Create Sensor
# =============
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Sensor Configuration\nConfigure and manage sensors to enable accurate data monitoring and analysis.'))).click()
time.sleep(3)
Sensor = wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.widget.Button[@content-desc="All Sensors"]')))
Sensor.click()

# Load sensor
load = wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Load Sensor')))
load.click()
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Add Sensor'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.widget.Button[@content-desc="Select Unit"]'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'harsh-L400'))).click()
sensor_name = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(0)')))
sensor_name.click()
sensor_name.send_keys("Test15DEC")
Mac_address = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(1)')))
Mac_address.click()
Mac_address.send_keys("00:1A:2B:7C:4D:5E")
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Add sensor'))).click()
time.sleep(2)
print("Sensor created Successfully")
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Load Sensor'))).click()

# Fuel sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Fuel Sensor'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Add Sensor'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.widget.Button[@content-desc="Select Unit"]'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'harsh-L400'))).click()
sensor_name = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(0)')))
sensor_name.click()
sensor_name.send_keys("Test15DEC")
Mac_address = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(1)')))
Mac_address.click()
Mac_address.send_keys("00:1A:8B:3C:4D:5E")
Tank_capacity = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(2)')))
Tank_capacity.click()
Tank_capacity.send_keys("10")
number_division = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(3)')))
number_division.click()
number_division.send_keys("1")

driver.execute_script("mobile: swipeGesture", {
    "left": 200,
    "top": 800,
    "width": 400,
    "height": 400,
    "direction": "up",
    "percent": 0.9
})

Tank_volume = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(4)')))
Tank_volume.click()
Tank_volume.send_keys("10")
ADC_value_1 = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(5)')))
ADC_value_1.click()
ADC_value_1.send_keys("4")
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Add sensor'))).click()
print("Sensor created Successfully")
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Fuel Sensor'))).click()

# Mileage Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Mileage Sensor'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Add Sensor'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.widget.Button[@content-desc="Select Unit"]'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'harsh-L400'))).click()
sensor_name = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(0)')))
sensor_name.click()
sensor_name.send_keys("Test15DEC")
Mac_address = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(1)')))
Mac_address.click()
Mac_address.send_keys("00:1A:2B:3C:4D:5E")
Unit_measurement = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(2)')))
Unit_measurement.click()
Unit_measurement.send_keys("Joule")
Description = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(3)')))
Description.click()
Description.send_keys("test")
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Add sensor'))).click()
time.sleep(2)
print("Sensor created Successfully")
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Mileage Sensor'))).click()

# Relative Odometer Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Relative Odometer Sensor'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Add Sensor'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.widget.Button[@content-desc="Select Unit"]'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'harsh-L400'))).click()
sensor_name = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(0)')))
sensor_name.click()
sensor_name.send_keys("Test15DEC")
Mac_address = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(1)')))
Mac_address.click()
Mac_address.send_keys("00:1A:2B:3C:4D:5E")
Unit_measurement = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(2)')))
Unit_measurement.click()
Unit_measurement.send_keys("Joule")
Description = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(3)')))
Description.click()
Description.send_keys("test")
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Add sensor'))).click()
time.sleep(2)
print("Sensor created Successfully")
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Relative Odometer Sensor'))).click()

# Engine Ignition Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Engine Ignition Sensor'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Add Sensor'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.widget.Button[@content-desc="Select Unit"]'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'harsh-L400'))).click()
sensor_name = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(0)')))
sensor_name.click()
sensor_name.send_keys("Test15DEC")
Mac_address = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(1)')))
Mac_address.click()
Mac_address.send_keys("00:1A:2B:3C:4D:5E")
Unit_measurement = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(2)')))
Unit_measurement.click()
Unit_measurement.send_keys("Joule")
time_out = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(3)')))
time_out.click()
time_out.send_keys("60")
consumption = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(4)')))
consumption.click()
consumption.send_keys("0.8")
Description = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(5)')))
Description.click()
Description.send_keys("Test")
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Add sensor'))).click()
time.sleep(2)
print("Sensor created Successfully")
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Engine Ignition Sensor'))).click()

# Panic Button Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Panic Button Sensor'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Add Sensor'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.widget.Button[@content-desc="Select Unit"]'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'harsh-L400'))).click()
sensor_name = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(0)')))
sensor_name.click()
sensor_name.send_keys("Test15DEC")
Mac_address = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(1)')))
Mac_address.click()
Mac_address.send_keys("00:1A:2B:3C:4D:5E")
Unit_measurement = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(2)')))
Unit_measurement.click()
Unit_measurement.send_keys("Joule")
Description = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(3)')))
Description.click()
Description.send_keys("Test")
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Add sensor'))).click()
time.sleep(2)
print("Sensor created Successfully")
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Panic Button Sensor'))).click()

# Private Mode Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Private Mode Sensor'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Add Sensor'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.widget.Button[@content-desc="Select Unit"]'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'harsh-L400'))).click()
sensor_name = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(0)')))
sensor_name.click()
sensor_name.send_keys("Test15DEC")
Mac_address = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(1)')))
Mac_address.click()
Mac_address.send_keys("00:1A:2B:3C:4D:5E")
Unit_measurement = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(2)')))
Unit_measurement.click()
Unit_measurement.send_keys("Joule")
time_out = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(3)')))
time_out.click()
time_out.send_keys("60")
Description = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(4)')))
Description.click()
Description.send_keys("Test")
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Add sensor'))).click()
time.sleep(2)
print("Sensor created Successfully")
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Private Mode Sensor'))).click()

# Real-Time Motion Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Real-Time Motion Sensor'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Add Sensor'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.widget.Button[@content-desc="Select Unit"]'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'harsh-L400'))).click()
sensor_name = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(0)')))
sensor_name.click()
sensor_name.send_keys("Test15DEC")
Mac_address = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(1)')))
Mac_address.click()
Mac_address.send_keys("00:1A:2B:3C:4D:5E")
Unit_measurement = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(2)')))
Unit_measurement.click()
Unit_measurement.send_keys("Joule")
time_out = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(3)')))
time_out.click()
time_out.send_keys("60")
Description = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(4)')))
Description.click()
Description.send_keys("Test")
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Add sensor'))).click()
time.sleep(2)
print("Sensor created Successfully")
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Real-Time Motion Sensor'))).click()

# Custom Digital Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Custom Digital Sensor'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Add Sensor'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.widget.Button[@content-desc="Select Unit"]'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'harsh-L400'))).click()
sensor_name = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(0)')))
sensor_name.click()
sensor_name.send_keys("Test15DEC")
Mac_address = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(1)')))
Mac_address.click()
Mac_address.send_keys("00:1A:2B:3C:4D:5E")
Unit_measurement = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(2)')))
Unit_measurement.click()
Unit_measurement.send_keys("Joule")
time_out = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(3)')))
time_out.click()
time_out.send_keys("60")
Description = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(4)')))
Description.click()
Description.send_keys("Test")
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Add sensor'))).click()
time.sleep(2)
print("Sensor created Successfully")
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Custom Digital Sensor'))).click()

# Voltage Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Voltage Sensor'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Add Sensor'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.widget.Button[@content-desc="Select Unit"]'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'harsh-L400'))).click()
sensor_name = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(0)')))
sensor_name.click()
sensor_name.send_keys("Test15DEC")
Mac_address = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(1)')))
Mac_address.click()
Mac_address.send_keys("00:1A:2B:3C:4D:5E")
Unit_measurement = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(2)')))
Unit_measurement.click()
Unit_measurement.send_keys("Joule")
filter_level = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(3)')))
filter_level.click()
filter_level.send_keys("60")
Description = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(4)')))
Description.click()
Description.send_keys("Test")
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Add sensor'))).click()
time.sleep(2)
print("Sensor created Successfully")
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Voltage Sensor'))).click()

# Accelerometer Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Accelerometer Sensor'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.view.View[@content-desc="Add Sensor"]'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.widget.Button[@content-desc="Select Unit"]'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'harsh-L400'))).click()
sensor_name = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(0)')))
sensor_name.click()
sensor_name.send_keys("Test15DEC")
Mac_address = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(1)')))
Mac_address.click()
Mac_address.send_keys("00:1A:2B:3C:4D:5E")
Unit_measurement = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(2)')))
Unit_measurement.click()
Unit_measurement.send_keys("Joule")
filter_level = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(3)')))
filter_level.click()
filter_level.send_keys("60")
Description = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(4)')))
Description.click()
Description.send_keys("Test")
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Add sensor'))).click()
time.sleep(2)
print("Sensor created Successfully")
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Accelerometer Sensor'))).click()

# Temperature Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Temperature Sensor'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.view.View[@content-desc="Add Sensor"]'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.widget.Button[@content-desc="Select Unit"]'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'harsh-L400'))).click()
sensor_name = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(0)')))
sensor_name.click()
sensor_name.send_keys("Test15DEC")
Mac_address = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(1)')))
Mac_address.click()
Mac_address.send_keys("00:1A:2B:3C:4D:5E")
Unit_measurement = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(2)')))
Unit_measurement.click()
Unit_measurement.send_keys("Joule")
filter_level = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(3)')))
filter_level.click()
filter_level.send_keys("60")
Description = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(4)')))
Description.click()
Description.send_keys("Test")
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Add sensor'))).click()
time.sleep(2)
print("Sensor created Successfully")
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Temperature Sensor'))).click()

# Temperature Coefficient Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Temperature Coefficient Sensor'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.view.View[@content-desc="Add Sensor"]'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.widget.Button[@content-desc="Select Unit"]'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'harsh-L400'))).click()
sensor_name = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(0)')))
sensor_name.click()
sensor_name.send_keys("Test15DEC")
Mac_address = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(1)')))
Mac_address.click()
Mac_address.send_keys("00:1A:2B:3C:4D:5E")
Description = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(2)')))
Description.click()
Description.send_keys("Test")
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Add sensor'))).click()
time.sleep(2)
print("Sensor created Successfully")
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Temperature Coefficient Sensor'))).click()

# Engine Revolution Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Engine Revolution Sensor'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.view.View[@content-desc="Add Sensor"]'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.widget.Button[@content-desc="Select Unit"]'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'harsh-L400'))).click()
sensor_name = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(0)')))
sensor_name.click()
sensor_name.send_keys("Test15DEC")
Mac_address = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(1)')))
Mac_address.click()
Mac_address.send_keys("00:1A:2B:3C:4D:5E")
Unit_measurement = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(2)')))
Unit_measurement.click()
Unit_measurement.send_keys("Joule")
filter_level = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(3)')))
filter_level.click()
filter_level.send_keys("60")
Description = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(4)')))
Description.click()
Description.send_keys("Test")
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Add sensor'))).click()
time.sleep(2)
print("Sensor created Successfully")
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Engine Revolution Sensor'))).click()

# Engine Efficiency Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Engine Efficiency Sensor'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.view.View[@content-desc="Add Sensor"]'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.widget.Button[@content-desc="Select Unit"]'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'harsh-L400'))).click()
sensor_name = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(0)')))
sensor_name.click()
sensor_name.send_keys("Test15DEC")
Mac_address = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(1)')))
Mac_address.click()
Mac_address.send_keys("00:1A:2B:3C:4D:5E")
Unit_measurement = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(2)')))
Unit_measurement.click()
Unit_measurement.send_keys("Joule")
time_out = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(3)')))
time_out.click()
time_out.send_keys("60")
Description = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(4)')))
Description.click()
Description.send_keys("Test")
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Add sensor'))).click()
time.sleep(2)
print("Sensor created Successfully")
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Engine Efficiency Sensor'))).click()

# Absolute Engine Hours Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Absolute Engine Hours Sensor'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.view.View[@content-desc="Add Sensor"]'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.widget.Button[@content-desc="Select Unit"]'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'harsh-L400'))).click()
sensor_name = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(0)')))
sensor_name.click()
sensor_name.send_keys("Test15DEC")
Mac_address = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(1)')))
Mac_address.click()
Mac_address.send_keys("00:1A:2B:3C:4D:5E")
Unit_measurement = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(2)')))
Unit_measurement.click()
Unit_measurement.send_keys("Joule")
time_out = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(3)')))
time_out.click()
time_out.send_keys("60")
consumption = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(4)')))
consumption.click()
consumption.send_keys("Test")
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Add sensor'))).click()
time.sleep(2)
print("Sensor created Successfully")
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Absolute Engine Hours Sensor'))).click()

# Relative Engine Hours Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Relative Engine Hours Sensor'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.view.View[@content-desc="Add Sensor"]'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.widget.Button[@content-desc="Select Unit"]'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'harsh-L400'))).click()
sensor_name = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(0)')))
sensor_name.click()
sensor_name.send_keys("Test15DEC")
Mac_address = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(1)')))
Mac_address.click()
Mac_address.send_keys("00:1A:2B:3C:4D:5E")
Unit_measurement = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(2)')))
Unit_measurement.click()
Unit_measurement.send_keys("Joule")
time_out = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(3)')))
time_out.click()
time_out.send_keys("60")
consumption = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(4)')))
consumption.click()
consumption.send_keys("Test")
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Add sensor'))).click()
time.sleep(2)
print("Sensor created Successfully")
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Relative Engine Hours Sensor'))).click()

# Impulse Fuel Consumption Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Impulse Fuel Consumption Sensor'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.view.View[@content-desc="Add Sensor"]'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.widget.Button[@content-desc="Select Unit"]'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'harsh-L400'))).click()
sensor_name = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(0)')))
sensor_name.click()
sensor_name.send_keys("Test15DEC")
Mac_address = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(1)')))
Mac_address.click()
Mac_address.send_keys("00:1A:2B:3C:4D:5E")
Unit_measurement = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(2)')))
Unit_measurement.click()
Unit_measurement.send_keys("Joule")
Description = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(3)')))
Description.click()
Description.send_keys("test")
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Add sensor'))).click()
time.sleep(2)
print("Sensor created Successfully")
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Impulse Fuel Consumption Sensor'))).click()

# Absolute Fuel Consumption Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Absolute Fuel Consumption Sensor'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.view.View[@content-desc="Add Sensor"]'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.widget.Button[@content-desc="Select Unit"]'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'harsh-L400'))).click()
sensor_name = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(0)')))
sensor_name.click()
sensor_name.send_keys("Test15DEC")
Mac_address = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(1)')))
Mac_address.click()
Mac_address.send_keys("00:1A:2B:3C:4D:5E")
Unit_measurement = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(2)')))
Unit_measurement.click()
Unit_measurement.send_keys("Joule")
time_out = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(3)')))
time_out.click()
time_out.send_keys("60")
Description = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(4)')))
Description.click()
Description.send_keys("test")
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Add sensor'))).click()
time.sleep(2)
print("Sensor created Successfully")
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Absolute Fuel Consumption Sensor'))).click()

# Instant Fuel Consumption Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Instant Fuel Consumption Sensor'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.view.View[@content-desc="Add Sensor"]'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.widget.Button[@content-desc="Select Unit"]'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'harsh-L400'))).click()
sensor_name = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(0)')))
sensor_name.click()
sensor_name.send_keys("Test15DEC")
Mac_address = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(1)')))
Mac_address.click()
Mac_address.send_keys("00:1A:2B:3C:4D:5E")
Unit_measurement = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(2)')))
Unit_measurement.click()
Unit_measurement.send_keys("Joule")
Description = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(3)')))
Description.click()
Description.send_keys("Test")
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Add sensor'))).click()
time.sleep(2)
print("Sensor created Successfully")
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Instant Fuel Consumption Sensor'))).click()

# Impulse Fuel Level Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Impulse Fuel Level Sensor'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.view.View[@content-desc="Add Sensor"]'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.widget.Button[@content-desc="Select Unit"]'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'harsh-L400'))).click()
sensor_name = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(0)')))
sensor_name.click()
sensor_name.send_keys("Test15DEC")
Mac_address = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(1)')))
Mac_address.click()
Mac_address.send_keys("00:1A:2B:3C:4D:5E")
Unit_measurement = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(2)')))
Unit_measurement.click()
Unit_measurement.send_keys("Joule")
filter_level = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(3)')))
filter_level.click()
filter_level.send_keys("60")
Description = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(4)')))
Description.click()
Description.send_keys("test")
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Add sensor'))).click()
time.sleep(2)
print("Sensor created Successfully")
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Impulse Fuel Level Sensor'))).click()

# Battery Level Sensor
# wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Battery Level Sensor'))).click()
# wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.view.View[@content-desc="Add Sensor"]'))).click()
# wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.widget.Button[@content-desc="Select Unit"]'))).click()
# wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'harsh-L400'))).click()
# sensor_name = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(0)')))
# sensor_name.click()
# sensor_name.send_keys("Test15DEC")
# Mac_address = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(1)')))
# Mac_address.click()
# Mac_address.send_keys("00:1A:2B:3C:4D:5E")
# Unit_measurement = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(2)')))
# Unit_measurement.click()
# Unit_measurement.send_keys("Joule")
# time_out = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(3)')))
# time_out.click()
# time_out.send_keys("60")
# battery_capacity = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(4)')))
# battery_capacity.click()
# battery_capacity.send_keys("600")
# wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'filtering type'))).click()
# wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'median filtering'))).click()
# min_charge_volume = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(5)')))
# min_charge_volume.click()
# min_charge_volume.send_keys("100")

# driver.execute_script("mobile: swipeGesture", {
#     "left": 200,
#     "top": 800,
#     "width": 400,
#     "height": 400,
#     "direction": "up",
#     "percent": 0.9
# })

# KilowartsHour= wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.widget.ScrollView/android.widget.EditText[7]')))
# KilowartsHour.click()
# KilowartsHour.send_keys("100")
# wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().description("Detect charges only during stops")'))).click()
# wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'yes'))).click()
# Description = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(7)')))
# Description.click()
# Description.send_keys("test")
# wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Add sensor'))).click()
# wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Battery Level Sensor'))).click()

# Counter Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Counter Sensor'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.view.View[@content-desc="Add Sensor"]'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.widget.Button[@content-desc="Select Unit"]'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'harsh-L400'))).click()
sensor_name = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(0)')))
sensor_name.click()
sensor_name.send_keys("Test15DEC")
Mac_address = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(1)')))
Mac_address.click()
Mac_address.send_keys("00:1A:2B:3C:4D:5E")
Unit_measurement = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(2)')))
Unit_measurement.click()
Unit_measurement.send_keys("Joule")

wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().description("counter type")'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'instant'))).click()
Description = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(3)')))
Description.click()
Description.send_keys("test")
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Add sensor'))).click()
time.sleep(2)
print("Sensor created Successfully")
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Counter Sensor'))).click()

# Custom Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Custom Sensor'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.view.View[@content-desc="Add Sensor"]'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.widget.Button[@content-desc="Select Unit"]'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'harsh-L400'))).click()
sensor_name = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(0)')))
sensor_name.click()
sensor_name.send_keys("Test15DEC")
Mac_address = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(1)')))
Mac_address.click()
Mac_address.send_keys("00:1A:2B:3C:4D:5E")
Unit_measurement = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(2)')))
Unit_measurement.click()
Unit_measurement.send_keys("Joule")
filter_level = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(3)')))
filter_level.click()
filter_level.send_keys("60")
time_out = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(4)')))
time_out.click()
time_out.send_keys("59")
Description = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(5)')))
Description.click()
Description.send_keys("Test")
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Add sensor'))).click()
time.sleep(2)
print("Sensor created Successfully")
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Custom Sensor'))).click()

# Driver Assignment
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Driver Assignment'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.view.View[@content-desc="Add Sensor"]'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.widget.Button[@content-desc="Select Unit"]'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'harsh-L400'))).click()
sensor_name = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(0)')))
sensor_name.click()
sensor_name.send_keys("Test15DEC")
Description = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(1)')))
Description.click()
Description.send_keys("Test")
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Add sensor'))).click()
time.sleep(2)
print("Sensor created Successfully")
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Driver Assignment'))).click()

# Passenger Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Passenger Sensor'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.view.View[@content-desc="Add Sensor"]'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.widget.Button[@content-desc="Select Unit"]'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'harsh-L400'))).click()
sensor_name = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(0)')))
sensor_name.click()
sensor_name.send_keys("Test15DEC")
Description = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(1)')))
Description.click()
Description.send_keys("Test")
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Add sensor'))).click()
time.sleep(2)
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Passenger Sensor'))).click()

# Pressure (Tpms) Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Pressure (Tpms) Sensor'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.view.View[@content-desc="Add Sensor"]'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.widget.Button[@content-desc="Select Unit"]'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'harsh-L400'))).click()
sensor_name = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(0)')))
sensor_name.click()
sensor_name.send_keys("Test15DEC")
Mac_address = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(1)')))
Mac_address.click()
Mac_address.send_keys("00:1A:2B:3C:4D:5E")
Description = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(2)')))
Description.click()
Description.send_keys("Test")
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Add sensor'))).click()
time.sleep(2)
print("Sensor created Successfully")
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Pressure (Tpms) Sensor'))).click()

# One Wire (Temp) Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'One Wire (Temp) Sensor'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.view.View[@content-desc="Add Sensor"]'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.widget.Button[@content-desc="Select Unit"]'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'harsh-L400'))).click()
sensor_name = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(0)')))
sensor_name.click()
sensor_name.send_keys("Test15DEC")
Mac_address = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(1)')))
Mac_address.click()
Mac_address.send_keys("00:1A:2B:3C:4D:5E")
Description = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(2)')))
Description.click()
Description.send_keys("Test")
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Add sensor'))).click()
time.sleep(2)
print("Sensor created Successfully")
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'One Wire (Temp) Sensor'))).click()

# Beacon Temp-Load Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Beacon Temp-Load Sensor'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.view.View[@content-desc="Add Sensor"]'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.widget.Button[@content-desc="Select Unit"]'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'harsh-L400'))).click()
sensor_name = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(0)')))
sensor_name.click()
sensor_name.send_keys("Test15DEC")
Mac_address = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(1)')))
Mac_address.click()
Mac_address.send_keys("00:1A:2B:3C:4D:5E")
Description = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(2)')))
Description.click()
Description.send_keys("Test")
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Add sensor'))).click()
time.sleep(2)
print("Sensor created Successfully")
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Beacon Temp-Load Sensor'))).click()

# Rfid Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Rfid Sensor'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.view.View[@content-desc="Add Sensor"]'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.widget.Button[@content-desc="Select Unit"]'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'harsh-L400'))).click()
sensor_name = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(0)')))
sensor_name.click()
sensor_name.send_keys("Test15DEC")
Mac_address = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(1)')))
Mac_address.click()
Mac_address.send_keys("00:1A:2B:3C:4D:5E")
Description = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(2)')))
Description.click()
Description.send_keys("Test")
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Add sensor'))).click()
time.sleep(2)
print("Sensor created Successfully")
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Rfid Sensor'))).click()

# Rs232-Camera Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Rs232-Camera Sensor'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.view.View[@content-desc="Add Sensor"]'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.widget.Button[@content-desc="Select Unit"]'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'harsh-L400'))).click()
sensor_name = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(0)')))
sensor_name.click()
sensor_name.send_keys("Test15DEC")
Description = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(1)')))
Description.click()
Description.send_keys("Test")
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Add sensor'))).click()
time.sleep(2)
print("Sensor created Successfully")

# ============
# Edit sensors
# ============

def editsensor(wait):
    try:
        wait.until(EC.element_to_be_clickable((
            AppiumBy.ANDROID_UIAUTOMATOR,
            'new UiSelector().className("android.widget.ImageView").instance(1)'
            ))).click()
        name = wait.until(EC.element_to_be_clickable((
            AppiumBy.ANDROID_UIAUTOMATOR,
            'new UiSelector().text("Test15DEC")'
            )))
        name.click()
        name.clear()
        name = wait.until(EC.element_to_be_clickable((
            AppiumBy.ANDROID_UIAUTOMATOR,
            'new UiSelector().className("android.widget.EditText").instance(0)'
            )))
        name.click()
        name.send_keys("Editing")
        driver.execute_script("mobile: swipeGesture", {
            "left": 200,
            "top": 800,
            "width": 400,
            "height": 400,
            "direction": "up",
            "percent": 0.9
        })
        update = wait.until(EC.element_to_be_clickable((
            AppiumBy.XPATH,
            '//android.widget.Button[@content-desc="Update Sensor"]'
            )))
        update.click()
        print("Sensor edited successfully")
        time.sleep(2)
    except Exception as e:
        print("Failed to edit sensor",e)
        time.sleep(2)

# Rs232-Camera Sensor
editsensor(wait)
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Rs232-Camera Sensor'))).click()

# Rfid Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Rfid Sensor'))).click()
editsensor(wait)
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Rfid Sensor'))).click()

# Beacon Temp-Load Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Beacon Temp-Load Sensor'))).click()
editsensor(wait)
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Beacon Temp-Load Sensor'))).click()

# One Wire (Temp) Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'One Wire (Temp) Sensor'))).click()
editsensor(wait)
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'One Wire (Temp) Sensor'))).click()

# Pressure (Tpms) Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Pressure (Tpms) Sensor'))).click()
editsensor(wait)
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Pressure (Tpms) Sensor'))).click()

# Passenger Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Passenger Sensor'))).click()
editsensor(wait)
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Passenger Sensor'))).click()

# Driver Assignment
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Driver Assignment'))).click()
editsensor(wait)
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Driver Assignment'))).click()

# Custom Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Custom Sensor'))).click()
editsensor(wait)
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Custom Sensor'))).click()

# Counter Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Counter Sensor'))).click()
editsensor(wait)
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Counter Sensor'))).click()

# Impulse Fuel Level Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Impulse Fuel Level Sensor'))).click()
editsensor(wait)
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Impulse Fuel Level Sensor'))).click()

# Absolute Fuel Consumption Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Absolute Fuel Consumption Sensor'))).click()
editsensor(wait)
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Absolute Fuel Consumption Sensor'))).click()

# Impulse Fuel Consumption Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Impulse Fuel Consumption Sensor'))).click()
editsensor(wait)
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Impulse Fuel Consumption Sensor'))).click()

# Relative Engine Hours Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Relative Engine Hours Sensor'))).click()
editsensor(wait)
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Relative Engine Hours Sensor'))).click()

# Absolute Engine Hours Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Absolute Engine Hours Sensor'))).click()
editsensor(wait)
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Absolute Engine Hours Sensor'))).click()

# Engine Efficiency Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Engine Efficiency Sensor'))).click()
editsensor(wait)
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Engine Efficiency Sensor'))).click()

# Engine Revolution Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Engine Revolution Sensor'))).click()
editsensor(wait)
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Engine Revolution Sensor'))).click()

# Temperature Coefficient Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Temperature Coefficient Sensor'))).click()
editsensor(wait)
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Temperature Coefficient Sensor'))).click()

# Temperature Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Temperature Sensor'))).click()
editsensor(wait)
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Temperature Sensor'))).click()

# Accelerometer Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Accelerometer Sensor'))).click()
editsensor(wait)
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Accelerometer Sensor'))).click()

# Voltage Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Voltage Sensor'))).click()
editsensor(wait)
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Voltage Sensor'))).click()

# Custom Digital Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Custom Digital Sensor'))).click()
editsensor(wait)
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Custom Digital Sensor'))).click()

# Real-Time Motion Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Real-Time Motion Sensor'))).click()
editsensor(wait)
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Real-Time Motion Sensor'))).click()

# Private Mode Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Private Mode Sensor'))).click()
editsensor(wait)
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Private Mode Sensor'))).click()

# Panic Button Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Panic Button Sensor'))).click()
editsensor(wait)
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Panic Button Sensor'))).click()

# Engine Ignition Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Engine Ignition Sensor'))).click()
editsensor(wait)
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Engine Ignition Sensor'))).click()

# Relative Odometer Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Relative Odometer Sensor'))).click()
editsensor(wait)
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Relative Odometer Sensor'))).click()

# Mileage Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Mileage Sensor'))).click()
editsensor(wait)
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Mileage Sensor'))).click()

# Fuel Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Fuel Sensor'))).click()
editsensor(wait)
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Fuel Sensor'))).click()

# Load Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Load Sensor'))).click()
editsensor(wait)

# =============
# Delete Sensor
# =============
def deleteSensor(wait):
    while True:
        try:
            delete_button = wait.until(EC.element_to_be_clickable((
                AppiumBy.ANDROID_UIAUTOMATOR,
                'new UiSelector().className("android.widget.ImageView").instance(2)'
                )))
            delete_button.click()
            confirm_button = wait.until(EC.element_to_be_clickable((
                AppiumBy.ACCESSIBILITY_ID,
                'Yes'
                )))
            confirm_button.click()
            time.sleep(2)
            print("Sensor deleted successfully")
        except TimeoutException:
            print("No more delete buttons found. Exiting loop.")
            break
        except NoSuchElementException:
            print("Delete button not found, exiting.")
            break
        except Exception as e:
            print("Unexpected error:", e)
            break

# load sensor
deleteSensor(wait)
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Load Sensor'))).click()

# Fuel Sensor
# wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Fuel Sensor'))).click()
# deleteSensor(wait)
# wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Fuel Sensor'))).click()

# Mileage Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Mileage Sensor'))).click()
deleteSensor(wait)
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Mileage Sensor'))).click()

# Relative Odometer Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Relative Odometer Sensor'))).click()
deleteSensor(wait)
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Relative Odometer Sensor'))).click()

# Engine Ignition Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Engine Ignition Sensor'))).click()
deleteSensor(wait)
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Engine Ignition Sensor'))).click()

# Panic Button Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Panic Button Sensor'))).click()
deleteSensor(wait)
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Panic Button Sensor'))).click()

# Private Mode Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Private Mode Sensor'))).click()
deleteSensor(wait)
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Private Mode Sensor'))).click()

# Real-Time Motion Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Real-Time Motion Sensor'))).click()
deleteSensor(wait)
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Real-Time Motion Sensor'))).click()

# Custom Digital Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Custom Digital Sensor'))).click()
deleteSensor(wait)
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Custom Digital Sensor'))).click()

# Voltage Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Voltage Sensor'))).click()
deleteSensor(wait)
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Voltage Sensor'))).click()

# Accelerometer Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Accelerometer Sensor'))).click()
deleteSensor(wait)
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Accelerometer Sensor'))).click()

# Temperature Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Temperature Sensor'))).click()
deleteSensor(wait)
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Temperature Sensor'))).click()

# Temperature Coefficient Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Temperature Coefficient Sensor'))).click()
deleteSensor(wait)
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Temperature Coefficient Sensor'))).click()

# Engine Revolution Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Engine Revolution Sensor'))).click()
deleteSensor(wait)
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Engine Revolution Sensor'))).click()

# Engine Efficiency Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Engine Efficiency Sensor'))).click()
deleteSensor(wait)
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Engine Efficiency Sensor'))).click()

# Absolute Engine Hours Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Absolute Engine Hours Sensor'))).click()
deleteSensor(wait)
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Absolute Engine Hours Sensor'))).click()

# Relative Engine Hours Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Relative Engine Hours Sensor'))).click()
deleteSensor(wait)
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Relative Engine Hours Sensor'))).click()

# Impulse Fuel Consumption Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Impulse Fuel Consumption Sensor'))).click()
deleteSensor(wait)
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Impulse Fuel Consumption Sensor'))).click()

# Absolute Fuel Consumption Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Absolute Fuel Consumption Sensor'))).click()
deleteSensor(wait)
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Absolute Fuel Consumption Sensor'))).click()

# Instant Fuel Consumption Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Instant Fuel Consumption Sensor'))).click()
deleteSensor(wait)
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Instant Fuel Consumption Sensor'))).click()

# Impulse Fuel Level Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Impulse Fuel Level Sensor'))).click()
deleteSensor(wait)
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Impulse Fuel Level Sensor'))).click()

# Counter Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Counter Sensor'))).click()
deleteSensor(wait)
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Counter Sensor'))).click()

# Custom Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Custom Sensor'))).click()
deleteSensor(wait)
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Custom Sensor'))).click()

# Driver Assignment
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Driver Assignment'))).click()
deleteSensor(wait)
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Driver Assignment'))).click()

# Passenger Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Passenger Sensor'))).click()
deleteSensor(wait)
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Passenger Sensor'))).click()

# Pressure (Tpms) Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Pressure (Tpms) Sensor'))).click()
deleteSensor(wait)
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Pressure (Tpms) Sensor'))).click()

# One Wire (Temp) Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'One Wire (Temp) Sensor'))).click()
deleteSensor(wait)
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'One Wire (Temp) Sensor'))).click()

# Beacon Temp-Load Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Beacon Temp-Load Sensor'))).click()
deleteSensor(wait)
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Beacon Temp-Load Sensor'))).click()

# Rfid Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Rfid Sensor'))).click()
deleteSensor(wait)
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Rfid Sensor'))).click()

# Rs232-Camera Sensor
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Rs232-Camera Sensor'))).click()
deleteSensor(wait)

# =======
# Log out
# =======
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.Button").instance(0)'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.ImageView").instance(0)'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Log Out'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().description("Logout")'))).click()
time.sleep(2)

# FInally quit the application
driver.quit()


