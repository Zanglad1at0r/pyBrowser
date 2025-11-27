import sys
from PyQt6.QtWidgets import *
from PyQt6.QtCore import *
from PyQt6.QtWebEngineWidgets import *


class WebBrowser():

    def __init__(self):

        self.window = QWidget()
        self.window.setWindowTitle("YouSurf")


        self.layout = QVBoxLayout()
        self.horizontal = QHBoxLayout()

        self.url_bar = QTextEdit()
        self.url_bar.setMaximumHeight(30)

        self.go_btn = QPushButton("Go")
        self.go_btn.setMinimumHeight(30)

        self.refresh_btn = QPushButton("refresh")
        self.refresh_btn.setMinimumHeight(30)


        self.back_btn = QPushButton("<")
        self.back_btn.setMinimumHeight(30)
        self.back_btn.setMaximumWidth(45)


        self.forward_btn = QPushButton(">")
        self.forward_btn.setMinimumHeight(30)
        self.forward_btn.setMaximumWidth(45)


        self.horizontal.addWidget(self.back_btn)
        self.horizontal.addWidget(self.forward_btn)
        self.horizontal.addWidget(self.refresh_btn)
        self.horizontal.addWidget(self.url_bar)
        self.horizontal.addWidget(self.go_btn)

        self.browser = QWebEngineView()

        self.go_btn.clicked.connect(lambda: self.navigate(self.url_bar.toPlainText()))
        self.refresh_btn.clicked.connect(lambda: self.navigate(self.browser.url().toString()))
        self.back_btn.clicked.connect(self.browser.back)
        self.forward_btn.clicked.connect(self.browser.forward)

        self.layout.addLayout(self.horizontal)
        self.layout.addWidget(self.browser)

        self.browser.setUrl(QUrl("https://google.com"))
        self.window.setLayout(self.layout)
        self.window.show()

    def navigate(self, url):
        if url != "":
            if not url.startswith("http"):            
                url = "http://" + url
                self.url_bar.setText(url)
        
            self.browser.setUrl(QUrl(url))



app = QApplication(sys.argv)
window = WebBrowser()
app.exec()
