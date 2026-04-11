import time
from datetime import date, timedelta
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

print("========================================")
print("🤖 MASTER SELENIUM DEMO: Role-Based Workflow")
print("========================================\n")

# 1. Open Google Chrome automatically
options = webdriver.ChromeOptions()
driver = webdriver.Chrome(options=options)
wait = WebDriverWait(driver, 5)

try:
    # -------------------------------------------------------------
    # PHASE 1: THE STUDENT REQUESTS A ROOM
    # -------------------------------------------------------------
    print("🎓 PHASE 1: Logging in as Student...")
    driver.get("http://127.0.0.1:8000/accounts/login/")
    driver.maximize_window()
    time.sleep(1)

    driver.find_element(By.NAME, "username").send_keys("student1")
    time.sleep(0.5)
    driver.find_element(By.NAME, "password").send_keys("testpass123")
    time.sleep(0.5)
    driver.find_element(By.XPATH, "//button[@type='submit']").click()
    
    wait.until(EC.presence_of_element_located((By.XPATH, "//*[contains(text(), 'Dashboard')]")))
    print("✅ Student Login Successful!")
    time.sleep(2)

    print("🏨 Student is browsing Guest Rooms...")
    driver.get("http://127.0.0.1:8000/guestroom/")
    time.sleep(2)
    
    print("🖱️ Student clicks 'Book This Room' on the first available room...")
    book_buttons = driver.find_elements(By.XPATH, "//a[contains(text(), 'Book This Room')]")
    if len(book_buttons) == 0:
        print("❌ No rooms exist to book! (Did you drop the database?)")
        exit()
    book_buttons[0].click()
    time.sleep(2)

    print("📝 Student is magically filling out the complex booking form...")
    driver.find_element(By.NAME, "guest_name").send_keys("Automated Parent Test")
    time.sleep(0.5)
    driver.find_element(By.NAME, "guest_details").send_keys("Selenium E2E Test demonstrating cross-account workflows.")
    time.sleep(0.5)
    
    # Generate dates dynamically so they are always in the future
    tomorrow = (date.today() + timedelta(days=1)).strftime('%Y-%m-%d')
    next_week = (date.today() + timedelta(days=3)).strftime('%Y-%m-%d')
    
    # We must use Javascript to set date values if the browser's datepicker intercepts standard typing
    driver.execute_script(f"document.getElementsByName('check_in')[0].value = '{tomorrow}';")
    time.sleep(0.5)
    driver.execute_script(f"document.getElementsByName('check_out')[0].value = '{next_week}';")
    time.sleep(1)

    print("🚀 Submitting Request to the server...")
    submit_btn = driver.find_element(By.XPATH, "//button[@type='submit']")
    driver.execute_script("arguments[0].scrollIntoView();", submit_btn) # scroll down
    time.sleep(1)
    submit_btn.click()
    time.sleep(3)

    # -------------------------------------------------------------
    # PHASE 2: SECURITY & SESSION CLEARING
    # -------------------------------------------------------------
    print("🔒 Erasing Student Session Cookies (Simulating strict Logout)...")
    driver.delete_all_cookies()
    time.sleep(2)

    # -------------------------------------------------------------
    # PHASE 3: THE TEACHER APPROVES THE REQUEST
    # -------------------------------------------------------------
    print("👩‍🏫 PHASE 2: Logging in as Teacher/Admin...")
    driver.get("http://127.0.0.1:8000/accounts/login/")
    time.sleep(1)
    driver.find_element(By.NAME, "username").send_keys("teacher1")
    time.sleep(0.5)
    driver.find_element(By.NAME, "password").send_keys("testpass123")
    time.sleep(0.5)
    driver.find_element(By.XPATH, "//button[@type='submit']").click()
    time.sleep(2)

    print("🔑 Teacher accesses the secure 'Room Approvals' dashboard...")
    driver.get("http://127.0.0.1:8000/guestroom/admin/")
    time.sleep(2)

    print("✅ Teacher clicks the 'Approve' button on the pending Student request...")
    approve_buttons = driver.find_elements(By.XPATH, "//button[contains(text(), 'Approve')]")
    if len(approve_buttons) > 0:
        approve_buttons[0].click()
        print("🎉 SUCCESS! Room Booked and Approved dynamically across 2 accounts in seconds.")
    else:
        print("⚠️ Found no pending bookings to approve. But navigation was successful!")
    
    time.sleep(4)

except Exception as e:
    print(f"❌ An error occurred: {e}")

finally:
    print("\n🛑 Master Demo complete. Closing browser in 5 seconds...")
    time.sleep(5)
    driver.quit()
