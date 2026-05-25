from PySide6.QtGui import QPixmap, QFont, QFontMetrics
from PySide6.QtWidgets import QWidget, QTableWidget, QTableWidgetItem, QListWidget, QVBoxLayout, QHBoxLayout, QLabel, \
    QListWidgetItem
from PySide6.QtCore import Qt, Signal, QTimer


class ListWidget(QListWidget):
    session_selected = Signal(str)
    def __init__(self):
        super().__init__()
        self.setStyleSheet("""QListWidget {
                           border: none;
                           outline: none;
                            background-color:#eeeef0;
                            
                            }
                            QListWidget::item:hover {
                            background-color: #e1e1e3;
                            }
                            QListWidget::item:selected {
                            background-color: #e1e1e3;
                            }
                            """)
        # self.setLayout(QVBoxLayout()) # 自己有内置的布局，不需要再自己设置
        self.itemClicked.connect(self.handle_session_selected)


    def add_session_item(self,call_name:str,calling_content:str):
        item = QListWidgetItem() # 创建一个QListWidgetItem对象
        session_widget = SessionItemWidget(call_name,calling_content)
        item.setSizeHint(session_widget.sizeHint()) # 设置item 和widget的高度一致；
        self.addItem(item) # 添加item
        self.setItemWidget(item, session_widget) # 设置item的widget




    def show_chat(self):
        self.clear()
        print(f'show_chat')
        for i in range(20):
            self.add_session_item(str(i),str(i)*100)

    def show_person(self):
        self.clear()
        print(f'show_person')
        for i in range(8):
            self.add_session_item(str(i),str(i*3))


    def show_collect(self):
        self.clear()
        for i in range(28):
            self.add_session_item(str(i),str(i*0.5))

    def handle_session_selected(self, item):
        i_widget =self.itemWidget(item) # 获取item的widget
        if i_widget:
            self.session_selected.emit(i_widget.c_name)





class SessionItemWidget(QWidget):
    def __init__(self,call_name:str,calling_content:str):
        super().__init__()
        self.setFixedHeight(50)
        item_layout = QHBoxLayout()
        item_layout.setContentsMargins(8, 0, 8, 0)
        item_layout.setSpacing(10)
        self.c_name =call_name
        self.c_content = calling_content

        avatar = QLabel()
        avatar.setPixmap(QPixmap(r'images/01.jpg').scaled(40, 40, Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation))
        item_layout.addWidget(avatar, alignment=Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)

        name_layout = QVBoxLayout()
        name_layout.setContentsMargins(0, 0, 0, 0)
        name_layout.setSpacing(5)
        name = QLabel(call_name)

        self.message = QLabel(calling_content)




        self.message.setWordWrap(False) # 文本不换行
        name_layout.addWidget(name, alignment=Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)
        name_layout.addWidget(self.message, alignment=Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)

        item_layout.addLayout(name_layout,1)
        self.setLayout(item_layout)
        self.update_text()

    def update_text(self):
        """封装文本更新逻辑"""
        # 修复点：先获取 QFontMetrics 实例
        font_metrics = QFontMetrics(self.message.font())
        available_width = self.message.width() - 10
        if available_width > 0:
            # 修复点：使用实例调用 elidedText
            el_txt = font_metrics.elidedText(self.c_content, Qt.TextElideMode.ElideRight, available_width)
            self.message.setText(el_txt)

    def resizeEvent(self, event):
        # 窗口大小改变时，更新文本显示
        self.update_text()
        super().resizeEvent(event)
