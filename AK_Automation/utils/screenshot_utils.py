import os
from datetime import datetime

def take_screenshot(driver, tc_id):
    folder = "reports/screenshots"
    os.makedirs(folder, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    path = f"{folder}/{tc_id}_{timestamp}.png"
    driver.save_screenshot(path)

    return path
