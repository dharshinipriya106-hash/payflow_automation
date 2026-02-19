from pages.admin_login import AdminLoginPage
from utils.xl_reporter import write_result
from utils.screenshot_utils import take_screenshot

def test_admin_should_land_dashboard(driver):
    tc_id = "ADMIN_TC_001"

    try:
        admin = AdminLoginPage(driver)
        admin.login_as_admin()

        # Expected Dashboard, but actual is Leads
        expected = "Dashboard page should load"
        actual = driver.current_url

        if "dashboard" in actual.lower():
            write_result(tc_id, "Admin Login", "Redirect to Dashboard", "-", expected, actual, "PASS")
        else:
            screenshot = take_screenshot(driver, tc_id)
            write_result(tc_id, "Admin Login", "Redirect to Dashboard", "-", expected, actual, "FAIL", screenshot)
            assert False, "Bug: Redirecting to Leads instead of Dashboard"

    except Exception as e:
        screenshot = take_screenshot(driver, tc_id)
        write_result(tc_id, "Admin Login", "Redirect to Dashboard", "-", "Dashboard", str(e), "FAIL", screenshot)
        raise
