from appium import webdriver
from appium.webdriver.common.appiumby import AppiumBy
from appium.options.android import UiAutomator2Options
from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import NoSuchElementException, TimeoutException
from selenium.webdriver.support import expected_conditions as EC
import time

# This script generate all reports in mobile app good Luck!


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

wait = WebDriverWait(driver,5)

# ===========
# My Functions
# ===========

def swipe_up(driver):
    size = driver.get_window_size()
    width = size['width']
    height = size['height']

    driver.execute_script("mobile: swipeGesture", {
        "left": width * 0.1,
        "top": height * 0.5,
        "width": width * 0.8,
        "height": height * 0.4,
        "direction": "up",
        "percent": 0.9
    })

def swipe_up_min(driver):
    size = driver.get_window_size()
    width = size['width']
    height = size['height']

    driver.execute_script("mobile: swipeGesture", {
        "left": width * 0.5,         # center horizontally
        "top": height * 0.7,         # start lower
        "width": width * 0.0,        # not needed much for vertical swipe
        "height": height * 0.2,      # small swipe area
        "direction": "up",
        "percent": 0.3               # shorter gesture (try 0.1–0.3)
    })


def vehicle_selector(wait):
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"Select Vehicle(s)"))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"UJJWAL"))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"harsh-L400"))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"HARSH_test"))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.widget.Button[@content-desc="Done"]'))).click()

def calender_time(wait):
    wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.view.View").instance(13)'))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'1, Wednesday, October 1, 2025'))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'OK'))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.view.View").instance(18)'))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'OK'))).click()

def calender_time_1217(wait):
    wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.view.View").instance(12)'))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'1, Wednesday, October 1, 2025'))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'OK'))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.view.View").instance(17)'))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'OK'))).click()
# login 
# driver.find_element(By.ID,"com.android.permissioncontroller:id/permission_allow_button").click()
# time.sleep(5)
username_filled = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().text("Prabir_5176")')))
username_filled.click()
username_filled.clear()
username = driver.find_element(By.XPATH,'//android.widget.ScrollView/android.widget.EditText[1]')
username.click()
username.send_keys("tarun_01")
time.sleep(1)
password_filled = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().text("••••••")')))
password_filled.click()
password_filled.clear()
password = driver.find_element(By.XPATH,'//android.widget.ScrollView/android.widget.EditText[2]')
password.click()
password.send_keys("12345")
time.sleep(2)
driver.find_element(By.XPATH,'//android.widget.Button[@content-desc="LOGIN"]').click()
# Reports
time.sleep(4)
reports = driver.find_element(By.XPATH,'//android.widget.ImageView[@content-desc="Reports"]')
reports.click()
try:
# =============
# Fleet Summary
# =============
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"Fleet Summary\nOverview of the fleet’s overall performance including trips, distance, and usage."))).click()
    vehicle_selector(wait)
    wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().description("Select Filter(s)")'))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"Location"))).click()
    # Columns
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"Vehicle No"))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"Total Idle Time"))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"Max Idle"))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"Max Speed"))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"Current Speed"))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"Ignition"))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"Total Alerts"))).click()
    swipe_up(driver)
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"Submit"))).click()
    time.sleep(3)
    print("Fleet Summary report generated")
    wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.Button").instance(0)'))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.Button").instance(0)'))).click()
#===============
# Distance Chart
#=============== 
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"Distance Chart\nGraphical representation of distance travelled over a given period."))).click()
    vehicle_selector(wait)
    calender_time(wait)
    min_distance = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(0)')))
    min_distance.click()
    min_distance.send_keys("10")
    max_distance = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(1)')))
    max_distance.click()
    max_distance.send_keys("1000")
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Units'))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Total(km)'))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Dates'))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Submit'))).click()
    time.sleep(3)
    print("Distance report generated")
    wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.Button").instance(0)'))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.Button").instance(0)'))).click()
# ===================
# Cumulative Distance
# ===================
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"Cumulative Distance\nTotal accumulated distance covered by the vehicle or fleet."))).click()
    vehicle_selector(wait)
    calender_time(wait)
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"Unit"))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"Start Date"))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"End Date"))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"Total Distance(KM)"))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"Submit"))).click()
    time.sleep(3)
    print("Cumulative Report Generated")
    wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.Button").instance(0)'))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.Button").instance(0)'))).click()
# ==================
# Vehicle Summary
# ==================
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"Vehicle Summary\nSummarized statistics of vehicle usage, performance, and efficiency."))).click()
    vehicle_selector(wait)
    calender_time_1217(wait)
    # Columns
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"Vehicle"))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"Total Distance"))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"Total Running Time"))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"Avg Speed"))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"Max Speed"))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"Total Idle Time"))).click()
    swipe_up(driver)
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Submit'))).click()
    time.sleep(3)
    print("Vehicle Summary report generated")
    time.sleep(5)
    wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.Button").instance(0)'))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.Button").instance(0)'))).click()
# =============
# Max Speed Report
# =============
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"Maxspeed Chart\nDisplays the maximum speeds recorded during trips in chart format."))).click()
    vehicle_selector(wait)
    calender_time(wait)
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"Units"))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"Dates"))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"Submit"))).click()
    time.sleep(3)
    print("Max Speed report generated")
    wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.Button").instance(0)'))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.Button").instance(0)'))).click()
# ===============
# Stoppage Summary Report
# ===============
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"Stoppage Summary\nDetails all stoppages with duration and location information."))).click()
    vehicle_selector(wait)
    calender_time_1217(wait)
    # Columns
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"Unit"))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"Driver"))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"IMEI"))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"Total distance"))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"Total running"))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"Avg speed"))).click()
    swipe_up(driver)
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Submit'))).click()
    time.sleep(3)
    print("Stoppage Summary report generated")
    wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.Button").instance(0)'))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.Button").instance(0)'))).click()
    swipe_up_min(driver)
# ================
# Running Summary
# ===============
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"Running Summary\nShows periods when the vehicle was actively running with distance and time."))).click()
    vehicle_selector(wait)
    calender_time(wait)
    # Columns
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"Unit"))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"Total running time"))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"Max Halt location"))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"Total distance"))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"Total idle time"))).click()
    swipe_up(driver)
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Submit'))).click()
    time.sleep(3)
    print("Running Summary report generated")
    wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.Button").instance(0)'))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.Button").instance(0)'))).click()
# ============
# Alert Summary
# ============
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"Alert\nLogs different types of alerts like overspeed, harsh braking, and violations."))).click()
    vehicle_selector(wait)
    calender_time(wait)
    # Columns
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"Unit"))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"Alert Name"))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"Count"))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Submit'))).click()
    time.sleep(3)
    print("Alert Summary report generated")
    wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.Button").instance(0)'))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.Button").instance(0)'))).click()
    swipe_up(driver)
# =============
# Driver Report
# =============
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"Driver Report\nAnalyzes trips and behaviors specific to individual drivers."))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"Select Driver"))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"testing11oct"))).click()
    calender_time_1217(wait)
    # Columns   
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"Unit"))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"Distance"))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"Total idle"))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"Over speeding"))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"Avg speed"))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Submit'))).click()
    time.sleep(3)
    print("Driver report generated")
    # wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.Button").instance(0)'))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.Button").instance(0)'))).click()
    swipe_up_min(driver)
# =============
# Temperature Report
# =============
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"Temperature\nMonitors and reports temperature variations from sensors."))).click()
    vehicle_selector(wait)
    calender_time(wait)
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"Date&Time"))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"Temperature(°C)"))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Submit'))).click()
    time.sleep(3)
    print("Temperature report generated")
    wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.Button").instance(0)'))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.Button").instance(0)'))).click()
    swipe_up(driver)
# ============
# driver Performance Report
# ============
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"Driver Performance\nHighlights driver behavior and efficiency metrics like fuel usage and safety."))).click()
    vehicle_selector(wait)
    calender_time(wait)
    # Columns   
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"Driver"))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"Max speed"))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"Total distance"))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"Avg speed"))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"Harsh acceleration"))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"Mileage"))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Submit'))).click()
    time.sleep(50)
    print("Driver Performance report generated")
    time.sleep(8)
    wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.Button").instance(0)'))).click()
    # wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.Button").instance(0)'))).click()
# ===============================
# Battery Charging Summary Report
# ===============================
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"Battery Charging Summary\nDetails charging and discharging patterns of vehicle batteries."))).click()
    vehicle_selector(wait)
    calender_time(wait)
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Submit'))).click()
    time.sleep(5)
    print("Battery Charging Summary report generated")
    wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.Button").instance(0)'))).click()
    # wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.Button").instance(0)'))).click()
# =================
# Engine Hours Report
# =================
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"Engine Hour\nReports engine usage duration for maintenance and performance tracking."))).click()
    vehicle_selector(wait)
    calender_time(wait)
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Submit'))).click()
    time.sleep(3)
    print("Engine Hours report generated")
    wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.Button").instance(0)'))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.Button").instance(0)'))).click() 

# ================
# Trip Report
# ================
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"Trip Report\nBreakdown of each trip with start/end time, distance, and duration."))).click()
    time.sleep(6)
    driver.find_element(By.XPATH,'//android.widget.Button[@content-desc="Select Vehicle"]').click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"UJJWAL"))).click()
    calender_time_1217(wait)
    # Columns
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"No of trip"))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"Initial location"))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"Final location"))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"Distance"))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"Driver"))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"Submit"))).click()
    time.sleep(10)
    print("Trip report generated")
    wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.Button").instance(0)'))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.Button").instance(0)'))).click()
# ==============
# Sensor Report
# ==============
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"Sensor Report\nTracks fuel usage patterns and efficiency metrics."))).click()
    time.sleep(6)
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Select sensor'))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"Fuel"))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().description("Select Vehicle")'))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"UJJWAL"))).click()
    calender_time(wait)
    # Columns
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"Unit"))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"Start Date & Time"))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"End Date & Time"))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"Final Fuel (Ltr)"))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"Distance"))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"Tank Capacity"))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,"Fuel Refill (Ltr)"))).click()
    swipe_up(driver)
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Submit'))).click()
    time.sleep(10)
    print("Sensor report generated")
    wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.Button").instance(0)'))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.Button").instance(0)'))).click()
# ============
# Final Logout 
# ============
    wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.ImageView").instance(0)'))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Log Out'))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().description("Logout")'))).click()
    time.sleep(2)            
except Exception:
    print("Failed to Generate report")
driver.quit()