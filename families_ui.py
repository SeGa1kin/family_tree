# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'families.ui'
##
## Created by: Qt User Interface Compiler version 6.11.2
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QAbstractItemView, QApplication, QDialog, QHeaderView,
    QLabel, QPushButton, QSizePolicy, QTableWidget,
    QTableWidgetItem, QWidget)

class Ui_Dialog(object):
    def setupUi(self, Dialog):
        if not Dialog.objectName():
            Dialog.setObjectName(u"Dialog")
        Dialog.resize(1040, 600)
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Ignored)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(Dialog.sizePolicy().hasHeightForWidth())
        Dialog.setSizePolicy(sizePolicy)
        Dialog.setStyleSheet(u"background-color: rgb(199, 199, 199);\n"
"color: rgb(0, 0, 0);")
        self.families_label = QLabel(Dialog)
        self.families_label.setObjectName(u"families_label")
        self.families_label.setGeometry(QRect(380, 80, 221, 31))
        font = QFont()
        font.setPointSize(15)
        self.families_label.setFont(font)
        self.families_label.setStyleSheet(u"color: rgb(0, 0, 0);")
        self.families_table = QTableWidget(Dialog)
        if (self.families_table.columnCount() < 4):
            self.families_table.setColumnCount(4)
        __qtablewidgetitem = QTableWidgetItem()
        self.families_table.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.families_table.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.families_table.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.families_table.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        self.families_table.setObjectName(u"families_table")
        self.families_table.setGeometry(QRect(150, 130, 661, 311))
        self.families_table.setStyleSheet(u"color: rgb(0, 0, 0);\n"
"background-color: rgb(255, 238, 228);")
        self.families_table.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.families_table.horizontalHeader().setMinimumSectionSize(140)
        self.families_table.horizontalHeader().setDefaultSectionSize(140)
        self.families_table.horizontalHeader().setStretchLastSection(True)
        self.families_table.verticalHeader().setStretchLastSection(False)
        self.CreateFamily_button = QPushButton(Dialog)
        self.CreateFamily_button.setObjectName(u"CreateFamily_button")
        self.CreateFamily_button.setGeometry(QRect(390, 450, 161, 26))
        self.CreateFamily_button.setStyleSheet(u"background-color: rgb(255, 254, 220);\n"
"color: rgb(0, 0, 0);")

        self.retranslateUi(Dialog)

        QMetaObject.connectSlotsByName(Dialog)
    # setupUi

    def retranslateUi(self, Dialog):
        Dialog.setWindowTitle(QCoreApplication.translate("Dialog", u"Dialog", None))
        self.families_label.setText(QCoreApplication.translate("Dialog", u"\u041c\u043e\u0438 \u0440\u043e\u0434\u043e\u0441\u043b\u043e\u0432\u043d\u044b\u0435:", None))
        ___qtablewidgetitem = self.families_table.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("Dialog", u"\u0418\u043c\u044f (\u043d\u0430\u0436\u043c\u0438\u0442\u0435, \u0447\u0442\u043e\u0431\u044b \u043e\u0442\u043a\u0440\u044b\u0442\u044c)", None))
        ___qtablewidgetitem1 = self.families_table.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("Dialog", u"\u0414\u043e\u0431\u0430\u0432\u043b\u0435\u043d\u0430", None))
        self.CreateFamily_button.setText(QCoreApplication.translate("Dialog", u"\u0421\u043e\u0437\u0434\u0430\u0442\u044c \u043d\u043e\u0432\u043e\u0435 \u0434\u0435\u0440\u0435\u0432\u043e", None))
    # retranslateUi

