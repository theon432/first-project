from PyQt5.QtCore import Qt
from PyQt5.QtGui import QMovie, QFont,QPixmap,QPainter
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QLabel, QVBoxLayout,QAbstractButton
from random import randint
from pyautogui import position


class PicButton(QAbstractButton):
    def __init__(self, pixmap, parent=None):
        super(PicButton, self).__init__(parent)
        self.pixmap = pixmap

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.drawPixmap(event.rect(), self.pixmap)

    def sizeHint(self):
        return self.pixmap.size()

class MyWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('Target')
        self.score_count = 0
        self.score = QLabel('00000',self)
        self.score.move(1250,15)
        self.score.setStyleSheet("color: red;")
        font = QFont('Boulder', 75)
        font.setBold(True)
        font.setItalic(True)
        self.score.setFont(font)

        self.score_lab = QLabel(self)
        self.score_pic = QPixmap('score.png')
        self.score_lab.setPixmap(self.score_pic)
        self.score_lab.move(450,20)

        self.explosion_lab = QLabel(self)
        self.explosion_gif = QMovie('boom.gif')
        self.explosion_lab.setMovie(self.explosion_gif)
        self.explosion_gif.setSpeed(200)
        self.explosion_gif.frameChanged.connect(self.Frame)
        self.explosion_gif.start()

        self.button = PicButton(QPixmap("target.png"), self)
        self.button.setFixedSize(80, 80)
        self.button.move(900,500)
        self.button.clicked.connect(self.move_target)

        self.setWindowFlags(Qt.FramelessWindowHint)
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.setWindowFlags(self.windowFlags() | Qt.WindowStaysOnTopHint)




    def move_target(self):
        self.score_count += 1
        position = self.button.pos()
        self.explosion_lab.move(position.x() - 65,position.y() - 80)
        self.explosion_gif.start()
        self.explosion_lab.show()
        self.button.move(randint(1,1800),randint(100,900))
        self.score.setText(str(self.score_count))

    def Frame(self):
        if self.explosion_gif.currentFrameNumber() == self.explosion_gif.frameCount()-10:
            self.explosion_gif.stop()
            self.explosion_lab.hide()




if __name__ == '__main__':
    app = QApplication([])
    window = MyWindow()
    window.showMaximized()
    app.exec_()

