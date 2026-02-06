from base_page import BasePage

class DashboardPage(BasePage):
    def __init__(self):
        super().__init__("https://mysite.com/dashboard")

    def logout(self):
        self.click("Logout Button")
        print("Redirecting to Login Page...")