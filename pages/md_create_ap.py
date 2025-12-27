from playwright.sync_api import Page, expect

class APCreatePage:

    def __init__(self, page: Page):
        self.page = page

    def create_ap_request(self, title: str,invoice: str):
        # ================= Vendor =================
        # self.page.locator(".ng-arrow-wrapper").first.wait_for(state="visible", timeout=5000)
        # self.page.get_by_role("option", name="\"Roth\"\"s (Locksmith)\"").click()
        self.page.locator(".ng-arrow-wrapper").first.click()
        self.page.get_by_role("option", name="\"Roth\"\"s (Locksmith)\"").click()
        self.page.wait_for_timeout(200) 

        self.page.locator("form").filter(has_text="Request Details Vendor *").get_by_placeholder("Enter Memo").click()
        self.page.locator("form").filter(has_text="Request Details Vendor *").get_by_placeholder("Enter Memo").fill(title)

        # ================= Invoice =================
        self.page.get_by_role("textbox", name="Enter Invoice Number").click()
        self.page.get_by_role("textbox", name="Enter Invoice Number").fill(invoice)

        # ================= Dates =================
        # self.page.locator(".ri-calendar-line").first.click()
        # self.page.get_by_text("14", exact=True).click()

        self.page.locator(".ri-calendar-line").first.click()
        self.page.get_by_text("14", exact=True).click()
        self.page.locator("div:nth-child(3) > .input-group > .input-group-append > .input-group-text > .ri-calendar-line").click()
        self.page.get_by_text("30").nth(1).click()

        # ================= Amount =================
        self.page.get_by_placeholder("$").first.click()
        self.page.get_by_placeholder("$").first.fill("100")
        self.page.get_by_role("button", name="Yes").first.click()
        self.page.get_by_role("button", name="Yes").nth(1).click()

        subsidiary = self.page.locator("ng-select[placeholder='Select subsidiary']")
        subsidiary.scroll_into_view_if_needed()
        subsidiary.locator(".ng-arrow-wrapper").click(force=True)

        self.page.wait_for_selector(".ng-dropdown-panel", state="visible")
        self.page.wait_for_selector(".ng-option", state="visible")

        self.page.locator(".ng-option", has_text="BAJCO ILLINOIS LLC").click(force=True)

        # Wait a bit to ensure Angular registers the selection
        self.page.wait_for_timeout(500)  # 0.5s

        # ================= COA Category =================
        coa = self.page.locator("ng-select[placeholder='Select COA Category']")
        coa.scroll_into_view_if_needed()
        coa.locator(".ng-arrow-wrapper").click(force=True)

        self.page.wait_for_selector(".ng-dropdown-panel", state="visible")
        self.page.wait_for_selector(".ng-option", state="visible")

        self.page.locator(".ng-option", has_text="89040-MI and KY/IL Locations").click(force=True)
        self.page.wait_for_timeout(500)

        # ================= Store(s) =================
        stores = self.page.locator("ng-select[placeholder='Select store(s)']")
        stores.scroll_into_view_if_needed()
        stores.locator(".ng-arrow-wrapper").click(force=True)

        self.page.wait_for_selector(".ng-dropdown-panel", state="visible")
        self.page.wait_for_selector(".ng-option", state="visible")

        # Select first store (checkbox style)
        self.page.locator(".ng-option").first.click(force=True)
        self.page.wait_for_timeout(500)

        # ================= Memo and Total Amount =================
        memo = self.page.locator("form").filter(has_text="Subsidiary/Affiliate/Store").get_by_placeholder("Enter Memo")
        memo.click()
        memo.fill("dfgdr")
        memo.press("Tab")  # Ensure Angular registers

        total = self.page.get_by_placeholder("Enter Total Amount")
        total.click()
        total.fill("100")
        total.press("Tab")  # Ensure Angular registers

        # self.page.locator("ng-select").filter(has_text="Select Allocate Amount").get_by_role("combobox").click()
        # self.page.get_by_role("option", name="Equally").click()
        # self.page.get_by_role("button", name="Done").click()

        # ================= Add Item =================
        add_item = self.page.get_by_role("button", name="Add Item")
        expect(add_item).to_be_enabled(timeout=5000)  # Wait until Angular enables it
        add_item.click()

        # ================= Create Request =================
        self.page.get_by_role("button", name="Create Request").click()
        with self.page.expect_navigation(url="**/accounts-payable/list**"):
            self.page.get_by_role("button", name="Create").click()
