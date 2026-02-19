from pages.admin_login import AdminLoginPage
from pages.leads_page import LeadsPage
from utils.xl_reporter import write_result
from utils.screenshot_utils import take_screenshot

def test_create_lead(driver):
    tc_id = "LEAD_TC_002"

    try:
        admin = AdminLoginPage(driver)
        admin.login_as_admin()

        leads = LeadsPage(driver)

        leads.click_new_event()
        leads.fill_step1("Hazel", "9000000000", "hazel@test.com")

        # Step 2
        leads.fill_step2("Hazel wedding", "50000", "Chennai")

        write_result(tc_id, "Leads", "Create Lead", "New Event → Step1 → Step2 → Create", 
                     "Lead should be created", "Lead created", "PASS")

    except Exception as e:
        screenshot = take_screenshot(driver, tc_id)
        write_result(tc_id, "Leads", "Create Lead", "New Event → Step1 → Step2 → Create", 
                     "Lead should be created", str(e), "FAIL", screenshot)
        raise
