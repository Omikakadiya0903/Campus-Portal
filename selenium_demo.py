import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

print("🤖 Initializing Selenium Robot...")

# 1. Open Google Chrome automatically
options = webdriver.ChromeOptions()
# We intentionally DO NOT use headless mode so you can watch it!
driver = webdriver.Chrome(options=options)

try:
    print("🌐 Navigating to Campus Portal Login...")
    # Go to the local dev server (Make sure runserver is running!)
    driver.get("http://127.0.0.1:8000/accounts/login/")
    driver.maximize_window()
    time.sleep(2) # Pause so you can see the screen

    print("🔑 Typing in credentials magically...")
    # Find the username box and type
    username_box = driver.find_element(By.NAME, "username")
    username_box.send_keys("student1")
    time.sleep(1)
    
    # Find the password box and type
    password_box = driver.find_element(By.NAME, "password")
    password_box.send_keys("testpass123")
    time.sleep(1)

    print("🖱️ Clicking Submit...")
    # Find the login button and click it
    submit_button = driver.find_element(By.XPATH, "//button[@type='submit']")
    submit_button.click()

    # Wait until Dashboard loads
    WebDriverWait(driver, 5).until(
        EC.presence_of_element_located((By.XPATH, "//*[contains(text(), 'Dashboard')]"))
    )
    print("✅ Login Successful! We are on the Dashboard.")
    time.sleep(3)

    print("🏨 Navigating to Guest Rooms...")
    driver.get("http://127.0.0.1:8000/guestroom/")
    time.sleep(3)
    
    print("📚 Checking Attendance Risk...")
    driver.get("http://127.0.0.1:8000/attendance/risk/")
    time.sleep(4)
    
    print("🤝 Networking on PartnerFi...")
    driver.get("http://127.0.0.1:8000/partnerfi/")
    time.sleep(3)

    print("💬 Checking Peer Discussions (Helpgroup)...")
    driver.get("http://127.0.0.1:8000/helpgroup/")
    time.sleep(3)

    print("🧘 Visiting Wellness Centre...")
    driver.get("http://127.0.0.1:8000/wellness/")
    time.sleep(3)

    print("🍔 Browsing Canteen Menus...")
    driver.get("http://127.0.0.1:8000/canteen/")
    time.sleep(3)

    print("📄 Accessing PYQ Resource Library...")
    driver.get("http://127.0.0.1:8000/pyqs/")
    time.sleep(3)

    print("🤖 Consulting the NLP Chatbot...")
    driver.get("http://127.0.0.1:8000/chatbot/")
    time.sleep(3)

    print("🚗 Checking Buggy Analytics Input...")
    driver.get("http://127.0.0.1:8000/buggy/")
    time.sleep(3)
    
    print("📈 Checking Buggy Analytics Charts...")
    driver.get("http://127.0.0.1:8000/buggy/analytics/")
    time.sleep(4)
    
    print("🎉 Live Selenium E2E Test completed successfully! All features visited.")

except Exception as e:
    print(f"❌ An error occurred: {e}")

finally:
    print("🛑 Closing the automated browser in 3 seconds...")
    time.sleep(3)
    driver.quit()
