from PySide6.QtWidgets import QButtonGroup, QWidget, QVBoxLayout, QPushButton, QTableWidget, QTableWidgetItem
from qfluentwidgets import FluentIcon as FIF
from PySide6.QtCore import Qt, Signal, QSize


class NavigationBar(QWidget):
    page_switched = Signal(str) # 不能在init 内定义，
    def __init__(self):
        super().__init__()



        self.layout = QVBoxLayout()
        self.layout.setContentsMargins(5, 10, 5, 10)
        self.layout.setSpacing(5) # 管按钮之间的距离,跟stylesheet中的margin 一个意思
        self.setLayout(self.layout)
        self.layout.setAlignment(Qt.AlignmentFlag.AlignTop) # 直接让布局顶部对齐，因为单独对里面的控件进行对齐设置好像没有效果

        self.chat_btn = QPushButton()
        self.chat_btn.setObjectName("chat_btn")
        self.chat_btn.setIcon(FIF.CHAT.icon())
        self.chat_btn.setIconSize(QSize(24, 24))
        self.chat_btn.setCheckable(True)

        self.person_btn = QPushButton()
        self.person_btn.setIconSize(QSize(24, 24))
        self.person_btn.setIcon(FIF.PEOPLE.icon())
        self.person_btn.setCheckable(True)

        self.collect_btn = QPushButton()
        self.collect_btn.setIconSize(QSize(24, 24))
        self.collect_btn.setIcon(FIF.BROOM.icon())
        self.collect_btn.setCheckable(True)

        self.button_group = QButtonGroup(self)
        self.button_group.addButton(self.chat_btn)
        self.button_group.addButton(self.person_btn)
        self.button_group.addButton(self.collect_btn)
        self.button_group.setExclusive(True) # 同一时间只能有一个按钮被选中
        # self.button_group.buttonClicked.connect(self.page_changed)

        self.layout.addWidget(self.chat_btn)
        self.layout.addWidget(self.person_btn)
        self.layout.addWidget(self.collect_btn)

        self.chat_btn.clicked.connect(lambda:self.page_changed('chat'))
        self.person_btn.clicked.connect(lambda:self.page_changed('person'))
        self.collect_btn.clicked.connect(lambda:self.page_changed('collect'))
        self.setStyleSheet("""QPushButton 
        {
        padding: 8px;
        border-radius: 4px;
        border: none;
        }
        #chat_btn {
        margin-top:30px;
        }
        QPushButton:hover {
            background-color: red;
        }
        QPushButton:pressed {
            background-color: blue;
        }
        QPushButton:checked {
            background-color: green;
        }
        QWidget {}
        background-color: #bdbfc8;
        """)
        self.chat_btn.setChecked(True)
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground)


    def page_changed(self, pageSender):

        self.page_switched.emit(pageSender)
        print(f'{pageSender} button clicked')



