class BasePage:
    def __init__(self, url):
        self.url = url

    def open(self):
        print(f"Opening URL: {self.url}")

    def click(self, element):
        print(f"Clicking on: {element}")

    def type_text(self, element, text):
        print(f"Typing '{text}' into {element}")