import sys

from PySide6.QtCore import Qt, Slot
from PySide6.QtGui import QResizeEvent
from PySide6.QtWidgets import QMainWindow, QApplication, QWidget, QSplitter, QHBoxLayout

from list_widget import ListWidget
from navigation_bar import NavigationBar


class MyWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.resize(800,600)
        self.setWindowTitle('Pyside 6 App')
        central_widget = QWidget()
        self.main_layout = QHBoxLayout()
        self.main_layout.setContentsMargins(0,0,0,0)
        self.main_layout.setSpacing(0)
        central_widget.setLayout(self.main_layout)
        self.setCentralWidget(central_widget)

        self._init_window()

    def _init_window(self):


        self.left_nav = NavigationBar()



        self.left_nav.setFixedWidth(64)
        self.main_layout.addWidget(self.left_nav)
        self.left_nav.page_switched.connect(self._handle_page_switched)




        self.list = ListWidget()

        self.list.setMinimumWidth(240)
        self.list.setMaximumWidth(420)
        self.splitter = QSplitter(Qt.Horizontal)
        self.main_layout.addWidget(self.splitter)
        self.splitter.addWidget(self.list)
        self.list.session_selected.connect(self._handle_session_selected)



        self.contents = QWidget()
        self.splitter.addWidget(self.contents)

        self.splitter.setStretchFactor(0, 1) # list 主动占满剩余空间的1份
        self.splitter.setStretchFactor(1, 2) # contents 主动占满剩余空间的2份
        self.splitter.setCollapsible(0, False) # list 不可折叠
        self.splitter.setHandleWidth(1)  # 设置句柄宽度
        self.splitter.setSizes([300, self.width() - 64 - 300]) # 初始比例设置（启动时的默认宽度）
        self.list.show_chat() # 显式初始化show chat（因为没有点击时，信号没有发射）

    def resizeEvent(self, event:QResizeEvent):
        if event.size().width() <380:
            print(f"Window width is less than 320:{event.size().width()}")
            self.splitter.setCollapsible(1,True)
            self.splitter.setSizes([420, self.width() - 64 - 420])

        super().resizeEvent(event) # 调用父类的事件处理函数，让事件继续传递
    @Slot(str)
    def _handle_page_switched(self, pageSender):

        if pageSender=='chat':
            self.list.show_chat()
        elif pageSender=='person':
            self.list.show_person()
        else:
            self.list.show_collect()

    @Slot(str)
    def _handle_session_selected(self, sessionSender):
        print(f"at main.py: Session selected: {sessionSender}")










if __name__ =='__main__':
    app = QApplication(sys.argv)
    window = MyWindow()
    window.show()
    sys.exit(app.exec())