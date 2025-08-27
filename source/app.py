import sys, os
sys.path.append(os.path.dirname(os.path.abspath(os.path.dirname(__file__))))
print(os.path.dirname(os.path.abspath(os.path.dirname(__file__))))
from PySide6.QtWidgets import QApplication
from PySide6.QtGui import QIcon
from source.Control.mainControl import MainController
def app():
    app = QApplication(sys.argv)
    app.setWindowIcon(QIcon('../resource/logo.png'))
    controller = MainController()
    controller.show_main_view()
    sys.exit(app.exec_())

#pyinstaller -w -F --icon=resource/logo.ico --add-data="./resource/*;resource" --hidden-import=source --name MDB_GUI_6 source/main.py


# if __name__ == '__main__':
#     app()
