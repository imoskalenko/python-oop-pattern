from base_page import BasePage

class LoginPage(BasePage):
    def __init__(self):
        super().__init__("https://mysite.com/login")

    def login(self, username, password):
        self.type_text("Username Field", username)
        self.type_text("Password Field", password)
        self.click("Login Button")
        return "Logged in successfully"