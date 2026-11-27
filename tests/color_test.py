### IMPORTANT: LINE FOR QT DESIGNER: WRITE THAT IN TERMINAL TO OPEN: pyside6-designer
import sys
import os
from PySide6.QtCore import Slot, Signal, QSize, Qt
from PySide6 import QtWidgets
from PySide6.QtGui import QPixmap, QImage
from PySide6.QtWidgets import (QDialog,
                               QWidget, 
                               QApplication, 
                               QFileDialog, 
                               QHBoxLayout, 
                               QVBoxLayout,
                               QLabel, 
                               QSlider,
                               QScrollBar,
                               QPushButton, 
                               QLayout, 
                               QTextEdit, 
                               QComboBox)
#structure d'une donnée
#---------------------------------------------------
# teinte : ----------------------------- | 65 |    |
#---------------------------------------------------
class ColorBar(QWidget):
    def __init__(self, parent:None, color: str="rainbow", type: str= None, default_number: int= 0):
        super().__init__(parent)
        # self._color= color
        # self._type= type
        # self._default= default_number
        self._slider_HSL_T= QSlider(Qt.Horizontal)
        self._slider_HSL_S= QSlider(Qt.Horizontal)
        self._slider_HSL_L= QSlider(Qt.Horizontal)

        # self._label_text= QLabel(self._type)
        # self._label_number= QLabel(self._default)

        self.__combo= QComboBox()
        self.__combo.addItem("HSL")
        self.__combo.addItem("RGB")
        # self.__combo.currentIndexChanged(self.__show_HSL)
        self._slider_HSL_T.setStyleSheet("""
        QSlider::groove:horizontal {
            border: 0px solid #999999;
            height: 9px; /* Hauteur de la barre */
            border-radius: 4px; /* Bords arrondis */
            
            /* Votre dégradé arc-en-ciel appliqué ici */
            background: qlineargradient(
                x1: 0, y1: 0, x2: 1, y2: 0,
                stop: 0 rgba(255, 0, 0, 255),
                stop: 0.17 rgba(255, 127, 0, 255),
                stop: 0.33 rgba(255, 255, 0, 255),
                stop: 0.5 rgba(0, 255, 0, 255),
                stop: 0.67 rgba(0, 0, 255, 255),
                stop: 0.83 rgba(75, 0, 130, 255),
                stop: 1 rgba(148, 0, 211, 255)
            );
        }
        """)
        self._slider_HSL_L.setStyleSheet("""
        QSlider::groove:horizontal {
            border: 0px solid #999999;
            height: 9px; /* Hauteur de la barre */
            border-radius: 4px; /* Bords arrondis */
            
            /* Votre dégradé arc-en-ciel appliqué ici */
            background: qlineargradient(
            x1: 0, y1: 0, x2: 1, y2: 0,
            stop: 0 rgba(0, 0, 0, 225),
            stop: 1 rgba(255, 255, 255, 255)
        );
            
        }

        """)
        self._layout= QVBoxLayout()
        self._layout.addWidget(self._slider_HSL_T)
        self._layout.addWidget(self._slider_HSL_L)
        self.setLayout(self._layout)


def main():
    app= QApplication(sys.argv)
    test= ColorBar(parent=None)
    test.show()

    sys.exit((app.exec_()))
    


if __name__== "__main__":
    main()






























class HSL(QWidget):
    def __init__(self, parent= None):
        super().__init__(parent)
        ...

        