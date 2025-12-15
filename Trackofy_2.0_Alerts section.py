from appium import webdriver
from appium.webdriver.common.appiumby import AppiumBy
from appium.options.android import UiAutomator2Options
from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# THis script creates/edit/delete all alerts in mobile app good Luck!!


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
time.sleep(4)

wait = WebDriverWait(driver,10)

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
time.sleep(6)
driver.find_element(By.XPATH,'//android.widget.ImageView[@content-desc="Setting"]').click()
time.sleep(3)
driver.find_element(AppiumBy.ACCESSIBILITY_ID, "Alert\nManage alerts smartly and keep your vehicles always secure.").click()
time.sleep(2)
# AC alert
driver.find_element(AppiumBy.XPATH,'//android.view.View[@content-desc="Add Alert"]').click()
time.sleep(2)
unit = driver.find_element(AppiumBy.XPATH,'//android.view.View[@content-desc="Tap to select units"]')
unit.click()
driver.find_element(AppiumBy.XPATH,'//android.widget.CheckBox[@content-desc="harsh-L400"]').click()
driver.find_element(AppiumBy.XPATH,'//android.widget.CheckBox[@content-desc="UJJWAL"]').click() 
done = driver.find_element(AppiumBy.ACCESSIBILITY_ID,'Done')
done.click()
time.sleep(2)
driver.find_element(AppiumBy.XPATH,'//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.widget.FrameLayout/android.view.View/android.view.View/android.view.View/android.view.View/android.view.View[2]/android.view.View[2]/android.widget.CheckBox[1]').click()
driver.find_element(AppiumBy.XPATH,'//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.widget.FrameLayout/android.view.View/android.view.View/android.view.View/android.view.View/android.view.View[2]/android.view.View[2]/android.widget.CheckBox[2]').click()
time.sleep(2)
driver.find_element(AppiumBy.XPATH,'//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.widget.FrameLayout/android.view.View/android.view.View/android.view.View/android.view.View/android.view.View[2]/android.view.View[2]/android.widget.CheckBox[3]').click()
driver.find_element(AppiumBy.XPATH,'//android.widget.Button[@content-desc="Save"]').click()

# Ignition Alert
wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.view.View[@content-desc="Ignition"]'))).click()
add = wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.view.View[@content-desc="Add Alert"]')))
add.click()

wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.view.View[@content-desc="Tap to select units"]'))).click()

driver.find_element(AppiumBy.XPATH,'//android.widget.CheckBox[@content-desc="harsh-L400"]').click()
driver.find_element(AppiumBy.XPATH,'//android.widget.CheckBox[@content-desc="UJJWAL"]').click()
driver.find_element(AppiumBy.ACCESSIBILITY_ID,'Done').click()
wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.widget.FrameLayout/android.view.View/android.view.View/android.view.View/android.view.View/android.view.View[2]/android.view.View[2]/android.widget.CheckBox[1]'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.widget.Button[@content-desc="Save"]'))).click()

# Main Power Alert
wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.view.View[@content-desc="Main Power"]'))).click()
add = wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.view.View[@content-desc="Add Alert"]')))
add.click()
wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.view.View[@content-desc="Tap to select units"]'))).click()

driver.find_element(AppiumBy.XPATH,'//android.widget.CheckBox[@content-desc="harsh-L400"]').click()
driver.find_element(AppiumBy.XPATH,'//android.widget.CheckBox[@content-desc="UJJWAL"]').click()
driver.find_element(AppiumBy.ACCESSIBILITY_ID,'Done').click()
wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.widget.FrameLayout/android.view.View/android.view.View/android.view.View/android.view.View/android.view.View[2]/android.view.View[2]/android.widget.CheckBox[1]'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.widget.FrameLayout/android.view.View/android.view.View/android.view.View/android.view.View/android.view.View[2]/android.view.View[2]/android.widget.CheckBox[4]'))).click()
phone = driver.find_element(By.XPATH,'//android.widget.EditText')
phone.click()
phone.send_keys("3456789021")
wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.widget.Button[@content-desc="Save"]'))).click()

# Panic Alert
wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.view.View[@content-desc="Panic"]'))).click()
add = wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.view.View[@content-desc="Add Alert"]')))
add.click()
wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.view.View[@content-desc="Tap to select units"]'))).click()

driver.find_element(AppiumBy.XPATH,'//android.widget.CheckBox[@content-desc="harsh-L400"]').click()
driver.find_element(AppiumBy.XPATH,'//android.widget.CheckBox[@content-desc="UJJWAL"]').click()
driver.find_element(AppiumBy.ACCESSIBILITY_ID,'Done').click()
wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.widget.FrameLayout/android.view.View/android.view.View/android.view.View/android.view.View/android.view.View[2]/android.view.View[2]/android.widget.CheckBox[1]'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.widget.Button[@content-desc="Save"]'))).click()

# Speed ALert
wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.view.View[@content-desc="Speed"]'))).click()
add = wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.view.View[@content-desc="Add Alert"]')))
add.click()
wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.view.View[@content-desc="Tap to select units"]'))).click()
driver.find_element(AppiumBy.ACCESSIBILITY_ID,'harsh-L400').click()
driver.find_element(AppiumBy.ACCESSIBILITY_ID,'UJJWAL').click()
driver.find_element(AppiumBy.ACCESSIBILITY_ID,'Done').click()
slider = wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.widget.SeekBar[@content-desc="5%, 20"]')))
# drag it horizontally (increase the value)
driver.execute_script("mobile: dragGesture", { 
    "elementId": slider.id, 
    "endX": 85, # new x-coordinate (right side) 
    "endY": 85 # y=0 means same vertical level 
})
wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.widget.FrameLayout/android.view.View/android.view.View/android.view.View/android.view.View/android.view.View[2]/android.view.View[2]/android.widget.CheckBox[1]'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.widget.Button[@content-desc="Save"]'))).click()

# Idle Alert
wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.view.View[@content-desc="Idle"]'))).click()
add = wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.view.View[@content-desc="Add Alert"]')))
add.click()
wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.view.View[@content-desc="Tap to select units"]'))).click()

driver.find_element(AppiumBy.XPATH,'//android.widget.CheckBox[@content-desc="harsh-L400"]').click()
driver.find_element(AppiumBy.XPATH,'//android.widget.CheckBox[@content-desc="UJJWAL"]').click()
driver.find_element(AppiumBy.ACCESSIBILITY_ID,'Done').click()
idle_time = wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.widget.EditText')))
idle_time.click()
idle_time.send_keys("85")
wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.widget.FrameLayout/android.view.View/android.view.View/android.view.View/android.view.View/android.view.View[2]/android.view.View[2]/android.widget.CheckBox[1]'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.widget.Button[@content-desc="Save"]'))).click()

# Temperature Alert
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Temperature'))).click()
add = wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.view.View[@content-desc="Add Alert"]')))
add.click()
wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.view.View[@content-desc="Tap to select units"]'))).click()
driver.find_element(AppiumBy.XPATH,'//android.widget.CheckBox[@content-desc="harsh-L400"]').click()
driver.find_element(AppiumBy.XPATH,'//android.widget.CheckBox[@content-desc="UJJWAL"]').click()
driver.find_element(AppiumBy.ACCESSIBILITY_ID,'Done').click()
min_temp = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(0)')))
min_temp.click()
min_temp.send_keys(34)
max_temp = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(1)')))
max_temp.click()
max_temp.send_keys(60)
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.CheckBox").instance(0)'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.widget.Button[@content-desc="Save"]'))).click()

# ============
# Editing alerts
# ============

# Temperature Alert
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.ImageView").instance(1)'))).click()
min_temp = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(0)')))
min_temp.click()
min_temp.clear()
min_temp.send_keys(31)
max_temp = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(1)')))
max_temp.click()
max_temp.clear()
max_temp.send_keys(59)
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().text("00:00")'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.Button").instance(0)'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().text("12")'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().text("12")'))).clear()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(0)'))).send_keys("10")
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().text("00")'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().text("00")'))).clear()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(1)'))).send_keys("15")
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'OK'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Update'))).click()


# idle Alert
wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.view.View[@content-desc="Idle"]'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.ImageView").instance(1)'))).click()
idle_time = wait.until(EC.element_to_be_clickable((AppiumBy.CLASS_NAME,'android.widget.EditText')))
idle_time.click()
idle_time.clear()
idle_time.send_keys("101")
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().text("00:00")'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.Button").instance(0)'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().text("12")'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().text("12")'))).clear()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(0)'))).send_keys("10")
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().text("00")'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().text("00")'))).clear()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(1)'))).send_keys("15")
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'OK'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.widget.FrameLayout/android.view.View/android.view.View/android.view.View/android.view.View/android.view.View[2]/android.view.View[2]/android.widget.CheckBox[2]'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.widget.FrameLayout/android.view.View/android.view.View/android.view.View/android.view.View/android.view.View[2]/android.view.View[2]/android.widget.EditText[2]'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.widget.FrameLayout/android.view.View/android.view.View/android.view.View/android.view.View/android.view.View[2]/android.view.View[2]/android.widget.EditText[2]'))).send_keys("2286567345")
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Update'))).click()

# Speed Alert
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Speed'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.ImageView").instance(1)'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().text("00:00")'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.Button").instance(0)'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().text("12")'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().text("12")'))).clear()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(0)'))).send_keys("10")
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().text("00")'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().text("00")'))).clear()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(1)'))).send_keys("30")
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'OK'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().text("23:30")'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.Button").instance(0)'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().text("11")'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().text("11")'))).clear()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(0)'))).send_keys("06")
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().text("30")'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().text("30")'))).clear()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(1)'))).send_keys("30")
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'OK'))).click()
slide_bar = driver.find_element(AppiumBy.CLASS_NAME,'android.widget.SeekBar')
driver.execute_script("mobile: dragGesture", { 
    "elementId": slide_bar.id, 
    "endX": 65, # new x-coordinate (right side) 
    "endY": 40 # y=0 means same vertical level 
})
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.CheckBox").instance(0)'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.CheckBox").instance(1)'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.CLASS_NAME,'android.widget.EditText'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.CLASS_NAME,'android.widget.EditText'))).send_keys("2345678902")
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Update'))).click()

# Panic Alert
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Panic'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.ImageView").instance(1)'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.CheckBox").instance(0)'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.CheckBox").instance(1)'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.CLASS_NAME,'android.widget.EditText'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.CLASS_NAME,'android.widget.EditText'))).send_keys("2345678902")
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Update'))).click()

# Main Power Alert
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Main Power'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.ImageView").instance(1)'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().text("00:00")'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.Button").instance(0)'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().text("12")'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().text("12")'))).clear()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(0)'))).send_keys("07")
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().text("00")'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().text("00")'))).clear()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(1)'))).send_keys("30")
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'OK'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().text("23:30")'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.Button").instance(0)'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().text("11")'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().text("11")'))).clear()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(0)'))).send_keys("05")
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().text("30")'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().text("30")'))).clear()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(1)'))).send_keys("30")
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'OK'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.CheckBox").instance(0)'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.CLASS_NAME,'android.widget.EditText'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.CLASS_NAME,'android.widget.EditText'))).clear()
wait.until(EC.element_to_be_clickable((AppiumBy.CLASS_NAME,'android.widget.EditText'))).send_keys("9810257203")
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Update'))).click()

# Ignition Alert
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Ignition'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.ImageView").instance(1)'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().text("00:00")'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.Button").instance(0)'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().text("12")'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().text("12")'))).clear()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(0)'))).send_keys("07")
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().text("00")'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().text("00")'))).clear()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(1)'))).send_keys("30")
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'OK'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().text("23:30")'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.Button").instance(0)'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().text("11")'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().text("11")'))).clear()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(0)'))).send_keys("05")
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().text("30")'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().text("30")'))).clear()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(1)'))).send_keys("30")
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'OK'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.CheckBox").instance(0)'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.CheckBox").instance(4)'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.CLASS_NAME,'android.widget.EditText'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.CLASS_NAME,'android.widget.EditText'))).clear()
wait.until(EC.element_to_be_clickable((AppiumBy.CLASS_NAME,'android.widget.EditText'))).send_keys("test@gmail.com")
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Update'))).click()

# AC alert
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'AC'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.ImageView").instance(1)'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().text("00:00")'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.Button").instance(0)'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().text("12")'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().text("12")'))).clear()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(0)'))).send_keys("02")
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().text("00")'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().text("00")'))).clear()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(1)'))).send_keys("30")
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'OK'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().text("23:30")'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.Button").instance(0)'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().text("11")'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().text("11")'))).clear()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(0)'))).send_keys("10")
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().text("30")'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().text("30")'))).clear()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(1)'))).send_keys("30")
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'OK'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.CheckBox").instance(1)'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.CheckBox").instance(2)'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.CheckBox").instance(3)'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.CheckBox").instance(4)'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(0)'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(0)'))).clear()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(0)'))).send_keys("9801723453")
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(1)'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(1)'))).clear()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.EditText").instance(1)'))).send_keys("Test@gmail.com")
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Update'))).click()

# ===============
# Delete Alerts
# ===============
def delete_alert(wait, times=1):
    for i in range(times):
        try:
            wait.until(EC.element_to_be_clickable((
                AppiumBy.ANDROID_UIAUTOMATOR,
                'new UiSelector().className("android.widget.ImageView").instance(2)'
            ))).click()
            wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, 'Yes'))).click()
            print(f"Success :) Alert Deleted {i + 1}")
        except Exception as e:
            print(f"Sorry:( Failed to delete alert {i + 1}: {e}")
        time.sleep(1)


# AC alerts
# wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.ImageView").instance(3)'))).click()
# wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Yes'))).click()
# wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.ImageView").instance(3)'))).click()
# wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Yes'))).click()
# wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.ImageView").instance(3)'))).click()
# wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Yes'))).click()
delete_alert(wait, times=2)

# Ignition Alerts
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Ignition'))).click()
# wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.ImageView").instance(3)'))).click()
# wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Yes'))).click()
# wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.ImageView").instance(3)'))).click()
# wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Yes'))).click()
# wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.ImageView").instance(3)'))).click()
# wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Yes'))).click()
delete_alert(wait, times=2)

# Mainpower Alerts
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Main Power'))).click()
# wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.ImageView").instance(3)'))).click()
# wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Yes'))).click()
# wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.ImageView").instance(3)'))).click()
# wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Yes'))).click()
# wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.ImageView").instance(3)'))).click()
# wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Yes'))).click()
delete_alert(wait, times=2)

# Panic Alerts
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Panic'))).click()
# wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.ImageView").instance(3)'))).click()
# wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Yes'))).click()
# wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.ImageView").instance(3)'))).click()
# wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Yes'))).click()
# wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.ImageView").instance(3)'))).click()
# wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Yes'))).click()
delete_alert(wait, times=2)

# Speed Alerts
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Speed'))).click()
# wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.ImageView").instance(3)'))).click()
# wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Yes'))).click()
# wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.ImageView").instance(3)'))).click()
# wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Yes'))).click()
# wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.ImageView").instance(3)'))).click()
# wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Yes'))).click()
delete_alert(wait, times=2)

# Idle Alerts
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Idle'))).click()
# wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.ImageView").instance(3)'))).click()
# wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Yes'))).click()
# wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.ImageView").instance(3)'))).click()
# wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Yes'))).click()
# wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.ImageView").instance(3)'))).click()
# wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Yes'))).click()
delete_alert(wait, times=2)

# Temperature Alert
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Temperature'))).click()
delete_alert(wait, times=2)

# Logout
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.Button").instance(0)'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().className("android.widget.ImageView").instance(0)'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID,'Log Out'))).click()
wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().description("Logout")'))).click()
time.sleep(2)

# FInally quit the application
driver.quit()