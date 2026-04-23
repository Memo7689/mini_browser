from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from PyQt5.QtGui import *
from PyQt5.QtWebEngineWidgets import *
import os
import sys
class Browser(QMainWindow):
    def __init__(self,*args,**kwargs):
        super(Browser,self).__init__(*args,**kwargs)
        self.setWindowIcon(QIcon("icon.ico"))
        self.window=QWidget()
        self.window.setWindowTitle("MEMO BROWSER")
        self.layout=QVBoxLayout()
        self.horizontal=QHBoxLayout()
        self.url_bar=QLineEdit()
        self.url_bar.setFixedHeight(30)
        # go button
        self.go_btn=QPushButton("Go")
        self.go_btn.setFixedHeight(30)
        # back button
        self.back_btn=QPushButton("Back")
        self.back_btn.setFixedHeight(30)
        # forward button
        self.forward_btn=QPushButton("Forward")
        self.forward_btn.setFixedHeight(30)
        self.browser=QWebEngineView()
        self.go_btn.clicked.connect(self.navigate)
        self.back_btn.clicked.connect(self.browser.back)
        self.forward_btn.clicked.connect(self.browser.forward)
        self.url_bar.returnPressed.connect(self.navigate)
        self.horizontal.addWidget(self.url_bar)
        self.horizontal.addWidget(self.go_btn)
        self.horizontal.addWidget(self.back_btn)
        self.horizontal.addWidget(self.forward_btn)
        self.layout.addLayout(self.horizontal)
        self.layout.addWidget(self.browser)
        self.browser.setUrl(QUrl.fromLocalFile("C:/Users/moeme/OneDrive/Desktop/mini_browser/index.html"))
        self.window.setLayout(self.layout)
        self.window.show()
    def navigate(self):
        url=self.url_bar.text().strip()
        if os.path.exists(url):
            qurl=QUrl.fromLocalFile(url)
        else:
            if not url.startswith("http"):
                url="http://"+url
            qurl=QUrl(url)
        self.browser.setUrl(qurl)
app = QApplication(sys.argv)
window = Browser()

if len(sys.argv) > 1:
    arg = sys.argv[1]

    if arg.startswith("http"):
        window.browser.setUrl(QUrl(arg))
    else:
        window.browser.setUrl(QUrl.fromLocalFile(arg))

app.exec_()