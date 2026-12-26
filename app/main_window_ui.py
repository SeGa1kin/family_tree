# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'main_window.ui'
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
from PySide6.QtWidgets import (QApplication, QCheckBox, QComboBox, QDateEdit,
    QGraphicsView, QGridLayout, QHBoxLayout, QLabel,
    QLineEdit, QMainWindow, QMenuBar, QPlainTextEdit,
    QPushButton, QRadioButton, QSizePolicy, QStatusBar,
    QTabWidget, QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(950, 820)
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(MainWindow.sizePolicy().hasHeightForWidth())
        MainWindow.setSizePolicy(sizePolicy)
        MainWindow.setMinimumSize(QSize(899, 600))
        MainWindow.setMaximumSize(QSize(16777215, 16777215))
        font = QFont()
        font.setBold(False)
        MainWindow.setFont(font)
        MainWindow.setStyleSheet(u"background-color: rgb(207, 207, 207);\n"
"color: rgb(0, 0, 0);")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.widget = QWidget(self.centralwidget)
        self.widget.setObjectName(u"widget")
        self.widget.setGeometry(QRect(10, 50, 311, 681))
        self.widget.setStyleSheet(u"background-color: rgb(255, 223, 190);")
        self.layoutWidget = QWidget(self.widget)
        self.layoutWidget.setObjectName(u"layoutWidget")
        self.layoutWidget.setGeometry(QRect(20, 440, 241, 151))
        self.verticalLayout = QVBoxLayout(self.layoutWidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.AddPartner_button = QPushButton(self.layoutWidget)
        self.AddPartner_button.setObjectName(u"AddPartner_button")
        font1 = QFont()
        font1.setPointSize(9)
        font1.setBold(False)
        self.AddPartner_button.setFont(font1)
        self.AddPartner_button.setStyleSheet(u"color: rgb(0, 0, 0);")

        self.verticalLayout.addWidget(self.AddPartner_button)

        self.AddChildren_button = QPushButton(self.layoutWidget)
        self.AddChildren_button.setObjectName(u"AddChildren_button")
        self.AddChildren_button.setFont(font1)
        self.AddChildren_button.setStyleSheet(u"color: rgb(0, 0, 0);")

        self.verticalLayout.addWidget(self.AddChildren_button)

        self.AddChildrenOneParent_button = QPushButton(self.layoutWidget)
        self.AddChildrenOneParent_button.setObjectName(u"AddChildrenOneParent_button")
        self.AddChildrenOneParent_button.setFont(font1)
        self.AddChildrenOneParent_button.setStyleSheet(u"color: rgb(0, 0, 0);")

        self.verticalLayout.addWidget(self.AddChildrenOneParent_button)

        self.AddBrotherSister_button = QPushButton(self.layoutWidget)
        self.AddBrotherSister_button.setObjectName(u"AddBrotherSister_button")
        self.AddBrotherSister_button.setFont(font1)
        self.AddBrotherSister_button.setStyleSheet(u"color: rgb(0, 0, 0);")

        self.verticalLayout.addWidget(self.AddBrotherSister_button)

        self.DeleteParents_button = QPushButton(self.layoutWidget)
        self.DeleteParents_button.setObjectName(u"DeleteParents_button")
        self.DeleteParents_button.setFont(font1)
        self.DeleteParents_button.setStyleSheet(u"color: rgb(0, 0, 0);")

        self.verticalLayout.addWidget(self.DeleteParents_button)

        self.AddParents_button = QPushButton(self.layoutWidget)
        self.AddParents_button.setObjectName(u"AddParents_button")
        self.AddParents_button.setFont(font1)
        self.AddParents_button.setStyleSheet(u"color: rgb(0, 0, 0);")

        self.verticalLayout.addWidget(self.AddParents_button)

        self.layoutWidget1 = QWidget(self.widget)
        self.layoutWidget1.setObjectName(u"layoutWidget1")
        self.layoutWidget1.setGeometry(QRect(30, 390, 231, 27))
        self.horizontalLayout = QHBoxLayout(self.layoutWidget1)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(0, 0, 0, 0)
        self.ok_button = QPushButton(self.layoutWidget1)
        self.ok_button.setObjectName(u"ok_button")
        self.ok_button.setFont(font1)
        self.ok_button.setStyleSheet(u"color: rgb(0, 0, 0);")

        self.horizontalLayout.addWidget(self.ok_button)

        self.cancel_button = QPushButton(self.layoutWidget1)
        self.cancel_button.setObjectName(u"cancel_button")
        self.cancel_button.setFont(font1)
        self.cancel_button.setStyleSheet(u"color: rgb(0, 0, 0);")

        self.horizontalLayout.addWidget(self.cancel_button)

        self.person_tabs = QTabWidget(self.widget)
        self.person_tabs.setObjectName(u"person_tabs")
        self.person_tabs.setGeometry(QRect(20, 110, 251, 281))
        self.person_tabs.setAutoFillBackground(False)
        self.person_tabs.setStyleSheet(u"background-color: rgb(255, 255, 255);\n"
"color: rgb(0, 0, 0);")
        self.tab = QWidget()
        self.tab.setObjectName(u"tab")
        self.layoutWidget2 = QWidget(self.tab)
        self.layoutWidget2.setObjectName(u"layoutWidget2")
        self.layoutWidget2.setGeometry(QRect(10, 10, 220, 208))
        self.gridLayout = QGridLayout(self.layoutWidget2)
        self.gridLayout.setObjectName(u"gridLayout")
        self.gridLayout.setContentsMargins(0, 0, 0, 0)
        self.patronymic_edit = QLineEdit(self.layoutWidget2)
        self.patronymic_edit.setObjectName(u"patronymic_edit")
        self.patronymic_edit.setStyleSheet(u"color: rgb(0, 0, 0);")

        self.gridLayout.addWidget(self.patronymic_edit, 2, 1, 1, 1)

        self.name_label = QLabel(self.layoutWidget2)
        self.name_label.setObjectName(u"name_label")
        self.name_label.setStyleSheet(u"color: rgb(0, 0, 0);")

        self.gridLayout.addWidget(self.name_label, 1, 0, 1, 1)

        self.patronymic_label = QLabel(self.layoutWidget2)
        self.patronymic_label.setObjectName(u"patronymic_label")
        self.patronymic_label.setStyleSheet(u"color: rgb(0, 0, 0);")

        self.gridLayout.addWidget(self.patronymic_label, 2, 0, 1, 1)

        self.Gender_Button_man = QRadioButton(self.layoutWidget2)
        self.Gender_Button_man.setObjectName(u"Gender_Button_man")

        self.gridLayout.addWidget(self.Gender_Button_man, 3, 1, 1, 1)

        self.date_edit = QDateEdit(self.layoutWidget2)
        self.date_edit.setObjectName(u"date_edit")
        self.date_edit.setAccelerated(False)
        self.date_edit.setDateTime(QDateTime(QDate(1752, 9, 30), QTime(15, 56, 2)))
        self.date_edit.setCalendarPopup(True)
        self.date_edit.setDate(QDate(1752, 9, 30))

        self.gridLayout.addWidget(self.date_edit, 4, 1, 1, 1)

        self.check_living = QCheckBox(self.layoutWidget2)
        self.check_living.setObjectName(u"check_living")
        self.check_living.setStyleSheet(u"background-color: rgb(165, 165, 165);")
        self.check_living.setChecked(True)

        self.gridLayout.addWidget(self.check_living, 5, 0, 1, 2)

        self.name_edit = QLineEdit(self.layoutWidget2)
        self.name_edit.setObjectName(u"name_edit")
        self.name_edit.setStyleSheet(u"color: rgb(0, 0, 0);")

        self.gridLayout.addWidget(self.name_edit, 1, 1, 1, 1)

        self.surname_label = QLabel(self.layoutWidget2)
        self.surname_label.setObjectName(u"surname_label")
        self.surname_label.setStyleSheet(u"color: rgb(0, 0, 0);")

        self.gridLayout.addWidget(self.surname_label, 0, 0, 1, 1)

        self.Gender_Button_women = QRadioButton(self.layoutWidget2)
        self.Gender_Button_women.setObjectName(u"Gender_Button_women")

        self.gridLayout.addWidget(self.Gender_Button_women, 3, 0, 1, 1)

        self.surname_edit = QLineEdit(self.layoutWidget2)
        self.surname_edit.setObjectName(u"surname_edit")
        self.surname_edit.setStyleSheet(u"color: rgb(0, 0, 0);")

        self.gridLayout.addWidget(self.surname_edit, 0, 1, 1, 1)

        self.data_label = QLabel(self.layoutWidget2)
        self.data_label.setObjectName(u"data_label")

        self.gridLayout.addWidget(self.data_label, 4, 0, 1, 1)

        self.death_date_edit = QDateEdit(self.layoutWidget2)
        self.death_date_edit.setObjectName(u"death_date_edit")

        self.gridLayout.addWidget(self.death_date_edit, 6, 1, 1, 1)

        self.label = QLabel(self.layoutWidget2)
        self.label.setObjectName(u"label")

        self.gridLayout.addWidget(self.label, 6, 0, 1, 1)

        self.person_tabs.addTab(self.tab, "")
        self.tab_2 = QWidget()
        self.tab_2.setObjectName(u"tab_2")
        self.layoutWidget3 = QWidget(self.tab_2)
        self.layoutWidget3.setObjectName(u"layoutWidget3")
        self.layoutWidget3.setGeometry(QRect(10, 40, 204, 124))
        self.gridLayout_2 = QGridLayout(self.layoutWidget3)
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.gridLayout_2.setContentsMargins(0, 0, 0, 0)
        self.email_edit = QLineEdit(self.layoutWidget3)
        self.email_edit.setObjectName(u"email_edit")
        self.email_edit.setStyleSheet(u"color: rgb(0, 0, 0);")

        self.gridLayout_2.addWidget(self.email_edit, 1, 1, 1, 1)

        self.email_label = QLabel(self.layoutWidget3)
        self.email_label.setObjectName(u"email_label")
        self.email_label.setStyleSheet(u"color: rgb(0, 0, 0);")

        self.gridLayout_2.addWidget(self.email_label, 1, 0, 1, 1)

        self.address_edit = QLineEdit(self.layoutWidget3)
        self.address_edit.setObjectName(u"address_edit")
        self.address_edit.setStyleSheet(u"color: rgb(0, 0, 0);")

        self.gridLayout_2.addWidget(self.address_edit, 2, 1, 1, 1)

        self.phone_edit = QLineEdit(self.layoutWidget3)
        self.phone_edit.setObjectName(u"phone_edit")
        self.phone_edit.setStyleSheet(u"color: rgb(0, 0, 0);")

        self.gridLayout_2.addWidget(self.phone_edit, 0, 1, 1, 1)

        self.address_label = QLabel(self.layoutWidget3)
        self.address_label.setObjectName(u"address_label")
        self.address_label.setStyleSheet(u"color: rgb(0, 0, 0);")

        self.gridLayout_2.addWidget(self.address_label, 2, 0, 1, 1)

        self.phone_label = QLabel(self.layoutWidget3)
        self.phone_label.setObjectName(u"phone_label")
        self.phone_label.setStyleSheet(u"color: rgb(0, 0, 0);")

        self.gridLayout_2.addWidget(self.phone_label, 0, 0, 1, 1)

        self.person_tabs.addTab(self.tab_2, "")
        self.tab_3 = QWidget()
        self.tab_3.setObjectName(u"tab_3")
        self.biography_label = QLabel(self.tab_3)
        self.biography_label.setObjectName(u"biography_label")
        self.biography_label.setGeometry(QRect(10, 30, 61, 71))
        self.biography_label.setStyleSheet(u"color: rgb(0, 0, 0);")
        self.biography_edit = QPlainTextEdit(self.tab_3)
        self.biography_edit.setObjectName(u"biography_edit")
        self.biography_edit.setGeometry(QRect(90, 10, 151, 241))
        self.biography_edit.setOverwriteMode(False)
        self.person_tabs.addTab(self.tab_3, "")
        self.relationship_button = QPushButton(self.widget)
        self.relationship_button.setObjectName(u"relationship_button")
        self.relationship_button.setGeometry(QRect(20, 10, 251, 25))
        font2 = QFont()
        font2.setFamilies([u"Noto Sans"])
        font2.setPointSize(5)
        font2.setBold(True)
        font2.setItalic(False)
        self.relationship_button.setFont(font2)
        self.relationship_button.setStyleSheet(u"color: rgb(0, 0, 0);\n"
"font: 700 5pt \"Noto Sans\";")
        self.relationship_label = QLabel(self.widget)
        self.relationship_label.setObjectName(u"relationship_label")
        self.relationship_label.setGeometry(QRect(10, 80, 291, 21))
        self.relationship_label.setStyleSheet(u"color: rgb(0, 0, 0);")
        self.relationship_label.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.personList_comboBox = QComboBox(self.widget)
        self.personList_comboBox.setObjectName(u"personList_comboBox")
        self.personList_comboBox.setGeometry(QRect(60, 50, 161, 26))
        self.personList_comboBox.setStyleSheet(u"color: rgb(0, 0, 0);")
        self.pdf_button = QPushButton(self.widget)
        self.pdf_button.setObjectName(u"pdf_button")
        self.pdf_button.setGeometry(QRect(90, 600, 101, 26))
        self.pdf_button.setStyleSheet(u"color: rgb(0, 0, 0);")
        self.help_label = QLabel(self.widget)
        self.help_label.setObjectName(u"help_label")
        self.help_label.setGeometry(QRect(10, 420, 261, 20))
        self.help_label.setStyleSheet(u"color: rgb(0, 0, 0);\n"
"font: 700 7pt;")
        self.relationship_label_2 = QLabel(self.widget)
        self.relationship_label_2.setObjectName(u"relationship_label_2")
        self.relationship_label_2.setGeometry(QRect(70, 40, 211, 16))
        self.relationship_label_2.setStyleSheet(u"color: rgb(0, 0, 0);\n"
"font: 700 5pt \"Noto Sans\";")
        self.relationship_label_2.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.FamilyTree_label = QLabel(self.centralwidget)
        self.FamilyTree_label.setObjectName(u"FamilyTree_label")
        self.FamilyTree_label.setGeometry(QRect(70, 20, 131, 21))
        font3 = QFont()
        font3.setFamilies([u"Andale Mono"])
        font3.setPointSize(14)
        font3.setBold(True)
        self.FamilyTree_label.setFont(font3)
        self.FamilyTree_label.setStyleSheet(u"color: rgb(255, 0, 0);\n"
"")
        self.tree_view = QGraphicsView(self.centralwidget)
        self.tree_view.setObjectName(u"tree_view")
        self.tree_view.setGeometry(QRect(320, 50, 601, 621))
        self.tree_view.setStyleSheet(u"background-color: rgb(255, 255, 255);")
        self.families_button = QPushButton(self.centralwidget)
        self.families_button.setObjectName(u"families_button")
        self.families_button.setGeometry(QRect(690, 20, 171, 26))
        self.families_button.setStyleSheet(u"color: rgb(0, 0, 0);\n"
"background-color: rgb(255, 250, 220);")
        self.find_comboBox = QComboBox(self.centralwidget)
        self.find_comboBox.setObjectName(u"find_comboBox")
        self.find_comboBox.setGeometry(QRect(720, 670, 151, 26))
        self.find_comboBox.setStyleSheet(u"background-color: rgb(255, 241, 199);\n"
"color: rgb(0, 0, 0);")
        self.find_label = QLabel(self.centralwidget)
        self.find_label.setObjectName(u"find_label")
        self.find_label.setGeometry(QRect(600, 670, 111, 20))
        self.find_label.setStyleSheet(u"color: rgb(0, 0, 0);")
        self.zoom_in_button = QPushButton(self.centralwidget)
        self.zoom_in_button.setObjectName(u"zoom_in_button")
        self.zoom_in_button.setGeometry(QRect(470, 670, 31, 31))
        self.zoom_in_button.setStyleSheet(u"color: rgb(0, 0, 0);\n"
"background-color: rgb(255, 232, 224);")
        self.zoom_out_button = QPushButton(self.centralwidget)
        self.zoom_out_button.setObjectName(u"zoom_out_button")
        self.zoom_out_button.setGeometry(QRect(430, 670, 31, 31))
        self.zoom_out_button.setStyleSheet(u"color: rgb(0, 0, 0);\n"
"background-color: rgb(255, 232, 224);")
        MainWindow.setCentralWidget(self.centralwidget)
        self.widget.raise_()
        self.FamilyTree_label.raise_()
        self.tree_view.raise_()
        self.families_button.raise_()
        self.find_label.raise_()
        self.find_comboBox.raise_()
        self.zoom_in_button.raise_()
        self.zoom_out_button.raise_()
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 950, 23))
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        self.person_tabs.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"\u0420\u043e\u0434\u043e\u0441\u043b\u043e\u0432\u043d\u0430\u044f", None))
        self.AddPartner_button.setText(QCoreApplication.translate("MainWindow", u"\u0414\u043e\u0431\u0430\u0432\u0438\u0442\u044c \u043f\u0430\u0440\u0442\u043d\u0435\u0440\u0430", None))
        self.AddChildren_button.setText(QCoreApplication.translate("MainWindow", u"\u0414\u043e\u0431\u0430\u0432\u0438\u0442\u044c \u0440\u0435\u0431\u0435\u043d\u043a\u0430 \u043e\u0442 \u0440\u043e\u0434\u0438\u0442\u0435\u043b\u0435\u0439", None))
        self.AddChildrenOneParent_button.setText(QCoreApplication.translate("MainWindow", u"\u0414\u043e\u0431\u0430\u0432\u0438\u0442\u044c \u0440\u0435\u0431\u0435\u043d\u043a\u0430 \u0431\u0435\u0437 \u043f\u0430\u0440\u0442\u043d\u0435\u0440\u0430", None))
        self.AddBrotherSister_button.setText(QCoreApplication.translate("MainWindow", u"\u0414\u043e\u0431\u0430\u0432\u0438\u0442\u044c \u0431\u0440\u0430\u0442\u0430/\u0441\u0435\u0441\u0442\u0440\u0443", None))
        self.DeleteParents_button.setText(QCoreApplication.translate("MainWindow", u"\u0423\u0434\u0430\u043b\u0438\u0442\u044c \u0447\u0435\u043b\u043e\u0432\u0435\u043a\u0430", None))
        self.AddParents_button.setText(QCoreApplication.translate("MainWindow", u"\u0414\u043e\u0431\u0430\u0432\u0438\u0442\u044c \u043d\u043e\u0432\u044b\u0445 \u0440\u043e\u0434\u0438\u0442\u0435\u043b\u0435\u0439", None))
        self.ok_button.setText(QCoreApplication.translate("MainWindow", u"\u041e\u041a", None))
        self.cancel_button.setText(QCoreApplication.translate("MainWindow", u"\u041e\u0442\u043c\u0435\u043d\u0430", None))
        self.name_label.setText(QCoreApplication.translate("MainWindow", u"\u0418\u043c\u044f:", None))
        self.patronymic_label.setText(QCoreApplication.translate("MainWindow", u"\u041e\u0442\u0447\u0435\u0441\u0442\u0432\u043e:", None))
        self.Gender_Button_man.setText(QCoreApplication.translate("MainWindow", u"\u041c\u0443\u0436\u0447\u0438\u043d\u0430", None))
        self.check_living.setText(QCoreApplication.translate("MainWindow", u"\u042d\u0442\u043e\u0442 \u0447\u0435\u043b\u043e\u0432\u0435\u043a \u0436\u0438\u0432", None))
        self.surname_label.setText(QCoreApplication.translate("MainWindow", u"\u0424\u0430\u043c\u0438\u043b\u0438\u044f:", None))
        self.Gender_Button_women.setText(QCoreApplication.translate("MainWindow", u"\u0416\u0435\u043d\u0449\u0438\u043d\u0430", None))
        self.data_label.setText(QCoreApplication.translate("MainWindow", u"\u0414\u0430\u0442\u0430 \u0440\u043e\u0436\u0434\u0435\u043d\u0438\u044f:", None))
        self.label.setText(QCoreApplication.translate("MainWindow", u"\u0414\u0430\u0442\u0430 \u0441\u043c\u0435\u0440\u0442\u0438:", None))
        self.person_tabs.setTabText(self.person_tabs.indexOf(self.tab), QCoreApplication.translate("MainWindow", u"\u041b\u0438\u0447\u043d\u044b\u0439", None))
        self.email_label.setText(QCoreApplication.translate("MainWindow", u"\u041f\u043e\u0447\u0442\u0430", None))
        self.address_edit.setText("")
        self.address_label.setText(QCoreApplication.translate("MainWindow", u"\u0410\u0434\u0440\u0435\u0441", None))
        self.phone_label.setText(QCoreApplication.translate("MainWindow", u"\u0422\u0435\u043b\u0435\u0444\u043e\u043d", None))
        self.person_tabs.setTabText(self.person_tabs.indexOf(self.tab_2), QCoreApplication.translate("MainWindow", u"\u041a\u043e\u043d\u0442\u0430\u043a\u0442", None))
        self.biography_label.setText(QCoreApplication.translate("MainWindow", u"\u0417\u0430\u043c\u0435\u0442\u043a\u0438", None))
        self.biography_edit.setPlainText(QCoreApplication.translate("MainWindow", u"\u041c\u0435\u0441\u0442\u043e  \u0440\u043e\u0436\u0434\u0435\u043d\u0438\u044f: \n"
"\n"
"\u041f\u0440\u043e\u0444\u0435\u0441\u0441\u0438\u044f: \n"
"\n"
"\u041a\u043e\u043c\u043f\u0430\u043d\u0438\u044f:\n"
"\n"
"\u0418\u043d\u0442\u0435\u0440\u0435\u0441\u044b:\n"
"\n"
"\u0412\u0438\u0434\u044b \u0434\u0435\u044f\u0442\u0435\u043b\u044c\u043d\u043e\u0441\u0442\u0438:\n"
"\n"
"\u0411\u0438\u043e\u0433\u0440\u0430\u0444\u0438\u0447\u0435\u0441\u043a\u0438\u0435 \u0437\u0430\u043c\u0435\u0442\u043a\u0438:", None))
        self.person_tabs.setTabText(self.person_tabs.indexOf(self.tab_3), QCoreApplication.translate("MainWindow", u"\u0411\u0438\u043e\u0433\u0440\u0430\u0444\u0438\u044f", None))
        self.relationship_button.setText(QCoreApplication.translate("MainWindow", u"\u041f\u043e\u043a\u0430\u0437\u0430\u0442\u044c \u043e\u0442\u043d\u043e\u0448\u0435\u043d\u0438\u0435 \u043a \u0432\u044b\u0431\u0440\u0430\u043d\u043d\u043e\u043c\u0443 \u0447\u0435\u043b\u043e\u0432\u0435\u043a\u0443 \u0432 \u0440\u043e\u0434\u043e\u0441\u043b\u043e\u0432\u043d\u043e\u0439: ", None))
        self.relationship_label.setText(QCoreApplication.translate("MainWindow", u"\u0422\u0438\u043f \u0440\u043e\u0434\u0441\u0442\u0432\u0430:", None))
        self.personList_comboBox.setCurrentText("")
        self.pdf_button.setText(QCoreApplication.translate("MainWindow", u"\u042d\u043a\u0441\u043f\u043e\u0440\u0442 \u0432 PDF", None))
        self.help_label.setText(QCoreApplication.translate("MainWindow", u"\u041d\u0430\u0436\u043c\u0438\u0442\u0435, \u0447\u0442\u043e\u0431\u044b \u0434\u043e\u0431\u0430\u0432\u0438\u0442\u044c \u0440\u043e\u0434\u0441\u0442\u0432\u0435\u043d\u043d\u0438\u043a\u043e\u0432 \u043a \u0447\u0435\u043b\u043e\u0432\u0435\u043a\u0443", None))
        self.relationship_label_2.setText(QCoreApplication.translate("MainWindow", u"\u0412\u044b\u0431\u0435\u0440\u0438\u0442\u0435 \u0447\u0435\u043b\u043e\u0432\u0435\u043a\u0430, \u0441 \u043a\u043e\u0442\u043e\u0440\u043e\u0433\u043e \u043d\u0430\u0447\u0430\u0442\u044c:", None))
        self.FamilyTree_label.setText(QCoreApplication.translate("MainWindow", u"\u0420\u043e\u0434\u043e\u0441\u043b\u043e\u0432\u043d\u0430\u044f", None))
        self.families_button.setText(QCoreApplication.translate("MainWindow", u"\u041c\u043e\u0438 \u0440\u043e\u0434\u043e\u0441\u043b\u043e\u0432\u043d\u044b\u0435", None))
        self.find_comboBox.setCurrentText("")
        self.find_label.setText(QCoreApplication.translate("MainWindow", u"\u041f\u043e\u0438\u0441\u043a \u0447\u0435\u043b\u043e\u0432\u0435\u043a\u0430:", None))
        self.zoom_in_button.setText(QCoreApplication.translate("MainWindow", u"+", None))
        self.zoom_out_button.setText(QCoreApplication.translate("MainWindow", u"-", None))
    # retranslateUi

