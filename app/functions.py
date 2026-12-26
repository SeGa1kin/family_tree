from PySide6.QtCore import Qt, QDate
from PySide6.QtWidgets import QApplication, QMainWindow, QGraphicsScene, QGraphicsView, QInputDialog, QMessageBox
from PySide6.QtPrintSupport import QPrinter
from PySide6.QtGui import QPainter
import os

from main_window_ui import Ui_MainWindow
from database import connect_db
from tree_view import render_tree, card_style
from partners import get_partners, add_partner

from family_dialog import show_families

def draw_tree(ui):
    """Читаем людей и браки из БД и передаём на отрисовку."""
    cursor = ui.connection.cursor()
    cursor.execute(
        """SELECT PERSON_ID, FIRST_NAME, LAST_NAME, FATHER_ID, MOTHER_ID, GENDER 
        FROM PERSON WHERE FAMILIES_ID = ? ORDER BY PERSON_ID""", (ui.family_id,),
    )
    people = cursor.fetchall()
    
    cursor.execute("SELECT HUSBAND_ID, WIFE_ID, IS_ACTIVE FROM MARRIAGE")
    marriages = cursor.fetchall()
    cursor.close()

    ui.people = people
    render_tree(ui, people, marriages, choose_person)
    load_person_list(ui)



def choose_person(ui, person_id):
    select_person(ui, person_id)
    for number, button in ui.tree_buttons.items():
        button.setStyleSheet(card_style(ui.tree_genders[number], number == person_id))

def selected_person(ui):
    """Пол и родители выбранного человека."""
    cursor = ui.connection.cursor()
    cursor.execute("""SELECT GENDER, FATHER_ID, MOTHER_ID FROM PERSON
                   WHERE PERSON_ID = ? AND FAMILIES_ID = ?""", (ui.person_id, ui.family_id))
    row = cursor.fetchone()
    cursor.close()
    return row


def insert_child(ui, father, mother, name):
    """Новый человек с полом U и указанными родителями."""
    cursor = ui.connection.cursor()
    cursor.execute(
        """INSERT INTO PERSON (FAMILIES_ID, FIRST_NAME, GENDER, IS_LIVING, FATHER_ID, MOTHER_ID)
        VALUES (?, ?, ?, ?, ?, ?)""",
        (ui.family_id, name, 'U', 1, father, mother),
    )
    ui.connection.commit()
    cursor.close()

def person_option(person):
    return f'{person[1] or ""} {person[2] or ""}'
def add_child(ui):
    if ui.person_id is None:
        return

    partners = get_partners(ui.connection, ui.family_id, ui.person_id)
    if not partners:
        QMessageBox.information(None, 'Добавление ребёнка', 'Сначала добавьте партнёра для выбранного человека.')
        return

    options = [person_option(p) for p in partners]
    selected, ok = QInputDialog.getItem(None, 'Добавление ребёнка','От какого партнёра ребёнок:', options, 0, False)
    if not ok:
        return

    partner = partners[options.index(selected)]
    father, mother = partner[3], partner[4]
    insert_child(ui, father, mother, 'Ребенок')
    draw_tree(ui)

def add_child_one_parent(ui):
    """Добавляет ребёнка только для одного родителя"""
    if ui.person_id is None:
        return
    gender = selected_person(ui)[0]

    if gender == 'M':
        father_id = ui.person_id
        mother_id = None
    elif gender == 'F':
        father_id = None
        mother_id = ui.person_id
    else:
        QMessageBox.information(None, 'Добавление ребёнка', 'У выбранного человека не указан пол.')
        return
    insert_child(ui, father_id, mother_id, 'Ребенок')
    draw_tree(ui)



def add_sibling(ui):
    """Брат или сестра — новый ребёнок тех же родителей."""
    if ui.person_id is None:
        return
    _, father, mother = selected_person(ui)
    if father is None and mother is None:
        QMessageBox.information(None, 'Брат/сестра', 'Сначала добавьте родителей')
        return
    insert_child(ui, father, mother, 'Брат/сестра')
    draw_tree(ui)


def add_partner_person(ui):
    if ui.person_id is None:
        return
    
    cursor = ui.connection.cursor()
    cursor.execute(
        "SELECT COUNT(*) FROM MARRIAGE WHERE HUSBAND_ID = ? OR WIFE_ID = ?",
        (ui.person_id, ui.person_id) )
    
    total = cursor.fetchone()[0]
    cursor.execute(
        "SELECT COUNT(*) FROM MARRIAGE WHERE (HUSBAND_ID = ? OR WIFE_ID = ?) AND IS_ACTIVE = 1",
        (ui.person_id, ui.person_id) )
    
    active_count = cursor.fetchone()[0]
    cursor.close()

    if total >= 2:
        QMessageBox.warning(None, 'Внимание', 'Нельзя добавить больше двух партнёров для одного человека')
        return

    answer = QMessageBox.question(
        None, 'Добавление', 'Это основной партнер или бывший?\n Да - основной партнер\n Нет - бывший партнер'
    )
    active = 1 if answer == QMessageBox.StandardButton.Yes else 0
    

    gender = selected_person(ui)[0]
    add_partner(ui.connection, ui.family_id, ui.person_id, gender, active)
    draw_tree(ui)


def zoom(ui, factor):
    ui.tree_view.scale(factor, factor)


def add_parents(ui):
    """Создаём родителей и записываем их номера ребёнку"""
    if ui.person_id is None:
        return
    
    cursor = ui.connection.cursor()
    cursor.execute(
        """SELECT FATHER_ID, MOTHER_ID FROM PERSON
        WHERE PERSON_ID = ? AND FAMILIES_ID = ?""",
        (ui.person_id, ui.family_id),
    )
    father_id, mother_id = cursor.fetchone()

    if father_id is not None and mother_id is not None:
        cursor.close()
        QMessageBox.information(None, "Добавление родителей", "У выбранного человека уже есть родители.")
        return
    
    if father_id is None:
        cursor.execute(
        """INSERT INTO PERSON (FAMILIES_ID, FIRST_NAME, GENDER, IS_LIVING) 
        VALUES (?, ?, ?, ?) RETURNING PERSON_ID""", (ui.family_id, "Отец", "M", 1) )
        father_id = cursor.fetchone()[0]
        
        
    if mother_id is None:
        cursor.execute(
        """INSERT INTO PERSON (FAMILIES_ID, FIRST_NAME, GENDER, IS_LIVING) 
        VALUES (?, ?, ?, ?) RETURNING PERSON_ID""", (ui.family_id, "Мать", "F", 1) )
        mother_id = cursor.fetchone()[0]

    cursor.execute(
        "INSERT INTO MARRIAGE (HUSBAND_ID, WIFE_ID, IS_ACTIVE) VALUES (?, ?, ?)",
        (father_id, mother_id, 1) )

    cursor.execute(
        "UPDATE PERSON SET FATHER_ID = ?, MOTHER_ID = ? WHERE PERSON_ID = ? AND FAMILIES_ID = ?",
        (father_id, mother_id, ui.person_id, ui.family_id) )
        
    ui.connection.commit()
    cursor.close()
    draw_tree(ui)


def delete_parent(ui):
    """Удаляет человека, если это не разделит древо."""
    if ui.person_id is None:
        return

    person_id = ui.person_id
    cursor = ui.connection.cursor()

    cursor.execute(
        "SELECT COUNT(*) FROM PERSON WHERE FAMILIES_ID = ?",
        (ui.family_id,)
    )
    people_count = cursor.fetchone()[0]

    if people_count <= 1:
        cursor.close()
        QMessageBox.warning(None,"Удаление", "Этот человек последний в древе и не может быть удалён.")
        return

    cursor.execute(
        """SELECT COUNT(*) FROM PERSON
           WHERE FATHER_ID = ? OR MOTHER_ID = ?""",
        (person_id, person_id)
    )
    children_count = cursor.fetchone()[0]

    cursor.execute(
        """SELECT COUNT(*) FROM MARRIAGE
           WHERE HUSBAND_ID = ? OR WIFE_ID = ?""",
        (person_id, person_id)
    )
    partners_count = cursor.fetchone()[0]
    cursor.close()

    _, father_id, mother_id = selected_person(ui)
    has_parents = father_id is not None or mother_id is not None

    if (partners_count > 1 or (has_parents and partners_count > 0) or (children_count > 0 and has_parents)):
        QMessageBox.warning(None,"Удаление",
            "Этот человек не может быть удалён, так как это разделит древо. Попробуйте сначала удалить внешних людей в древе.")
        return

    answer = QMessageBox.question(None, "Удаление", "Удалить выбранного человека?")
    if answer != QMessageBox.StandardButton.Yes:
        return

    cursor = ui.connection.cursor()

    cursor.execute(
        """DELETE FROM PERSON WHERE PERSON_ID = ? AND FAMILIES_ID = ?""",
        (person_id, ui.family_id)
    )
    ui.connection.commit()

    cursor.execute(
        """SELECT MIN(PERSON_ID) FROM PERSON WHERE FAMILIES_ID = ?""",
        (ui.family_id,)
    )
    first_person_id = cursor.fetchone()[0]
    cursor.close()

    select_person(ui, first_person_id)
    draw_tree(ui)


def load_person_list(ui):
    ui.personList_comboBox.clear()
    ui.find_comboBox.clear()
    
    cursor = ui.connection.cursor()
    cursor.execute(
        """SELECT PERSON_ID, FIRST_NAME, LAST_NAME, MIDDLE_NAME
        FROM PERSON
        WHERE FAMILIES_ID = ?
        ORDER BY LAST_NAME""",
        (ui.family_id,)
    )

    people = cursor.fetchall()
    cursor.close()

    for person_id, first_name, last_name, middle_name in people:
        name = (last_name or "") + " " + (first_name or "") + " " + (middle_name or "")
        if not name:
            name = "Неизвестный человек " + str(person_id)

        ui.personList_comboBox.addItem(name, person_id)
        ui.find_comboBox.addItem(name, person_id)

    ui.personList_comboBox.setCurrentIndex(-1)
    ui.find_comboBox.setCurrentIndex(-1)

def on_find_person_selected(ui):
    person_id = ui.find_comboBox.currentData()
    if person_id is None:
        return
    choose_person(ui, person_id)
    x, y = ui.tree_positions[person_id]
    ui.tree_view.centerOn(x, y)



def show_relationship(ui):
    a = ui.person_id                              # a кто выбран на дереве
    b = ui.personList_comboBox.currentData()      # b кто выбран в списке
    
    if a is None or b is None:
        ui.relationship_label.setText("Выберите человека")
        return

    rows = []
    for x, y in ui.tree_positions.values():
        if y not in rows:
            rows.append(y)
    rows.sort()

    row_a = rows.index(ui.tree_positions[a][1])
    row_b = rows.index(ui.tree_positions[b][1])
    diff = row_a - row_b                          # минус = b выше. плюс = b ниже

    if a == b:
        text = "Это тот же человек"
    elif diff == 0:
        text = "Одно поколение (брат/сестра, супруги)"
    elif diff == -1:
        text = "Родитель / дядя / тётя"
    elif diff == -2:
        text = "Дедушка / бабушка"
    elif diff == -3:
        text = "Прадедушка / прабабушка"
    elif diff == 1:
        text = "Ребёнок / племянник"
    elif diff == 2:
        text = "Внук / внучка"
    elif diff == 3:
        text = "Правнук / правнучка"
    elif diff < 0:
        text = "Предок, старше на " + str(-diff) + " пок."
    else:
        text = "Потомок, младше на " + str(diff) + " пок."

    ui.relationship_label.setText(text)


    

def export_to_pdf(ui):
    name, ok = QInputDialog.getText(None, "Сохранение", "Введите имя файла (без расширения):")
    if not ok or not name:
        return
    current_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "save")
    filepath = os.path.join(current_dir, name + ".pdf")
    printer = QPrinter(QPrinter.PrinterMode.HighResolution)
    printer.setOutputFormat(QPrinter.OutputFormat.PdfFormat)
    printer.setOutputFileName(filepath)
    painter = QPainter(printer)
    ui.scene.render(painter, printer.pageRect(QPrinter.Unit.DevicePixel), ui.scene.itemsBoundingRect(), Qt.AspectRatioMode.KeepAspectRatio)
    painter.end()
    QMessageBox.information(None, "Успех", f"Дерево сохранено в файл:\n{filepath}")


def setup_tree(ui, windows, connection):
    ui.connection = connection
    ui.scene = QGraphicsScene(windows)
    ui.tree_view.setScene(ui.scene)
    ui.tree_view.setDragMode(QGraphicsView.DragMode.ScrollHandDrag)

    cursor = connection.cursor()

    cursor.execute(
        """SELECT FIRST 1 FAMILIES_ID FROM FAMILIES
        ORDER BY CREATED DESC""" )
    family = cursor.fetchone()

    if family is None:
        cursor.execute(
            """INSERT INTO FAMILIES (NAME) VALUES (?)
            RETURNING FAMILIES_ID""",
            ("Моя семья",), )
        family_id = cursor.fetchone()[0]
    else:
        family_id = family[0]

    cursor.execute(
        """SELECT FIRST 1 PERSON_ID FROM PERSON 
        WHERE FAMILIES_ID = ? ORDER BY PERSON_ID""",
        (family_id,), )
    person = cursor.fetchone()

    if person is None:
        cursor.execute(
            """
            INSERT INTO PERSON (FAMILIES_ID, FIRST_NAME, GENDER, IS_LIVING)
            VALUES (?, ?, ?, ?)
            RETURNING PERSON_ID
            """,
            (family_id, "Я", "U", 1),
        )
        ui.person_id = cursor.fetchone()[0]
    else:
        ui.person_id = person[0]

    connection.commit()
    cursor.close()

    ui.family_id = family_id

    ui.ok_button.clicked.connect(lambda: ok_button(ui))
    ui.cancel_button.clicked.connect(lambda: cancel_button(ui))

    ui.AddParents_button.clicked.connect(lambda: add_parents(ui))
    ui.DeleteParents_button.clicked.connect(lambda: delete_parent(ui))

    ui.AddChildren_button.clicked.connect(lambda: add_child(ui))
    ui.AddChildrenOneParent_button.clicked.connect(lambda: add_child_one_parent(ui))
    ui.AddPartner_button.clicked.connect(lambda: add_partner_person(ui))
    ui.AddBrotherSister_button.clicked.connect(lambda: add_sibling(ui))

    ui.zoom_in_button.clicked.connect(lambda: zoom(ui, 1.25))
    ui.zoom_out_button.clicked.connect(lambda: zoom(ui, 0.8))

    ui.relationship_button.clicked.connect(lambda: show_relationship(ui))

    ui.find_comboBox.activated.connect(lambda: on_find_person_selected(ui))

    ui.pdf_button.clicked.connect(lambda: export_to_pdf(ui))


    # Дата рождения.
    ui.date_edit.setMinimumDate(QDate(100, 1, 1))
    ui.date_edit.setSpecialValueText("Не указана")
    ui.date_edit.setDate(QDate(100, 1, 1))

    # Дата смерти.
    ui.death_date_edit.setMinimumDate(QDate(100, 1, 1))
    ui.death_date_edit.setSpecialValueText("Не указана")
    ui.death_date_edit.setDate(QDate(100, 1, 1))
    ui.death_date_edit.setEnabled(False)

    ui.check_living.toggled.connect(
        lambda is_living: ui.death_date_edit.setDate(QDate(100, 1, 1)) 
        if is_living else None)

    select_person(ui, ui.person_id)
    draw_tree(ui)


def select_person(ui, person_id):
    """Читаем данные человека из БД и показываем в полях."""
    ui.person_id = person_id

    cursor = ui.connection.cursor()
    cursor.execute(
        """
        SELECT FIRST_NAME, LAST_NAME, MIDDLE_NAME,
               PHONE, EMAIL, ADDRESS, BIOGRAPHY,
               GENDER, BIRTH_DATE, DEATH_DATE, IS_LIVING
        FROM PERSON
        WHERE PERSON_ID = ?
        """,
        (person_id,),
    )

    (name, surname, patronymic,
    phone, email, address, biography,
    gender, birth_date, death_date, is_living) = cursor.fetchone()
    cursor.close()

    ui.person_name = name

    ui.name_edit.setText(name or "")
    ui.surname_edit.setText(surname or "")
    ui.patronymic_edit.setText(patronymic or "")

    ui.phone_edit.setText(phone or "")
    ui.email_edit.setText(email or "")
    ui.address_edit.setText(address or "")

    ui.biography_edit.setPlainText(biography or "Место рождения: \n\nПрофессия: \n\nКомпания:\n\nИнтересы:\n\nВиды деятельности:\n\nБиографические заметки:")

    ui.Gender_Button_women.setAutoExclusive(False)
    ui.Gender_Button_man.setAutoExclusive(False)

    ui.Gender_Button_women.setChecked(gender == "F")
    ui.Gender_Button_man.setChecked(gender == "M")

    ui.Gender_Button_women.setAutoExclusive(True)
    ui.Gender_Button_man.setAutoExclusive(True)

    if birth_date is not None:
        ui.date_edit.setDate(QDate(birth_date.year, birth_date.month, birth_date.day))
    else:
        ui.date_edit.setDate(QDate(1, 1, 1))

    if death_date is not None:
        ui.death_date_edit.setDate(QDate(death_date.year, death_date.month, death_date.day))
    else:
        ui.death_date_edit.setDate(QDate(1, 1, 1))

    
    ui.check_living.setChecked(is_living == 1)
    ui.death_date_edit.setEnabled(is_living == 0)


def ok_button(ui):
    """Сохраняем данные из полей в БД."""
    name = ui.name_edit.text() 
    gender = "U"
    if ui.Gender_Button_women.isChecked():
        gender = "F"
    elif ui.Gender_Button_man.isChecked():
        gender = "M"

    birth_date = None
    if ui.date_edit.date() != QDate(1, 1, 1):
        birth_date = ui.date_edit.date().toPython()

    is_living = int(ui.check_living.isChecked())

    death_date = None
    if is_living == 0:
        if ui.death_date_edit.date() != QDate(1, 1, 1):
            death_date = ui.death_date_edit.date().toPython()

    cursor = ui.connection.cursor()
    cursor.execute(
        """
        UPDATE PERSON
        SET FIRST_NAME = ?, LAST_NAME = ?, MIDDLE_NAME = ?,
            PHONE = ?, EMAIL = ?, ADDRESS = ?, BIOGRAPHY = ?,
            GENDER = ?, BIRTH_DATE = ?, DEATH_DATE = ?, IS_LIVING = ?
        WHERE PERSON_ID = ?
        """,
        (
            name,
            ui.surname_edit.text(),
            ui.patronymic_edit.text(),
            ui.phone_edit.text(),
            ui.email_edit.text(),
            ui.address_edit.text(),
            ui.biography_edit.toPlainText(),
            gender,
            birth_date,
            death_date,
            is_living,
            ui.person_id,
        ),
    )
    ui.connection.commit()
    cursor.close()

    ui.person_name = name

    draw_tree(ui)


def cancel_button(ui):
    """Возвращаем в поля данные из БД (отменяем правки)"""
    if ui.person_id is not None:
        select_person(ui, ui.person_id)
    else:
        ui.name_edit.clear()
        ui.surname_edit.clear()
        ui.patronymic_edit.clear()
        ui.phone_edit.clear()
        ui.email_edit.clear()
        ui.address_edit.clear()
        ui.biography_edit.clear()


def create_window():
    window = QMainWindow()

    ui = Ui_MainWindow()
    ui.setupUi(window)

    connection = connect_db()
    QApplication.instance().aboutToQuit.connect(connection.close)
    setup_tree(ui, window, connection)

    ui.families_button.clicked.connect(
        lambda: show_families(ui, window, select_person, draw_tree, cancel_button)
    )

    window.ui = ui
    return window