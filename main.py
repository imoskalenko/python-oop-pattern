from login_page import LoginPage
from dashboard_page import DashboardPage

# Тест-кейс: Логін і Вихід
print("--- Starting Test ---")

# Крок 1: Логін
login_page = LoginPage()
login_page.open()
print(login_page.login("admin", "12345"))

print("\n--- User is inside ---\n")

# Крок 2: Дешборд
dashboard = DashboardPage()
dashboard.open()
dashboard.logout()

print("--- Test Finished ---")