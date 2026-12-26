"""Окно со списком родословных: создание, выбор и удаление."""
from PySide6.QtCore import Qt, QTimer
from PySide6.QtWidgets import QDialog, QHeaderView, QInputDialog, QMessageBox, QPushButton, QTableWidgetItem
from families_ui import Ui_Dialog


def show_families(ui, window, select_person, draw_tree, cancel_button):
    dialog = QDialog(window)

    families_ui = Ui_Dialog()
    families_ui.setupUi(dialog)

    table = families_ui.families_table

    
    def load_families():
        cursor = ui.connection.cursor()
        cursor.execute(
            """SELECT FAMILIES_ID, NAME, CREATED 
            FROM FAMILIES ORDER BY NAME"""
        )
        families = cursor.fetchall()
        cursor.close()

        table.setRowCount(0)

        for family_id, name, created in families:
            row = table.rowCount()
            table.insertRow(row)

            # Название и скрытый номер семьи.
            item = QTableWidgetItem(name)
            item.setData(Qt.ItemDataRole.UserRole, family_id)
            table.setItem(row, 0, item)

            # Дата создания.
            date_text = created.strftime("%d.%m.%Y") if created else ""
            table.setItem(row, 1, QTableWidgetItem(date_text))

            rename = QPushButton("Переименовать")
            delete = QPushButton("Удалить")

            rename.clicked.connect(
                lambda checked=False, number=family_id, text=name:
                    rename_family(number, text)
            )

            delete.clicked.connect(
                lambda checked=False, number=family_id:
                    delete_family(number)
            )

            table.setCellWidget(row, 2, rename)
            table.setCellWidget(row, 3, delete)

        table.resizeColumnsToContents()

    def rename_family(family_id, old_name):
        name, ok = QInputDialog.getText(
            dialog, "Переименовать", "Название:", text=old_name
        )

        if ok:
            cursor = ui.connection.cursor()
            try:
                cursor.execute("UPDATE FAMILIES SET NAME = ? WHERE FAMILIES_ID = ?",
                (name, family_id), )
                ui.connection.commit()
            except Exception as error:
                ui.connection.rollback()
                QMessageBox.warning(dialog, "Ошибка", str(error))
            finally:
                cursor.close()

            load_families()

    def delete_family(family_id):
        answer = QMessageBox.question(dialog, "Удаление", "Удалить родословную?")
        if answer != QMessageBox.StandardButton.Yes:
            return
        
        cursor = ui.connection.cursor()

        cursor.execute(
            "DELETE FROM FAMILIES WHERE FAMILIES_ID = ?",
            (family_id,),
        )
        ui.connection.commit()
        cursor.close()

        if family_id == ui.family_id:
            ui.person_id = None
            cancel_button(ui)
            ui.scene.clear()

        load_families()

    def open_family(row, column):

        item = table.item(row, 0)
        family_id = item.data(Qt.ItemDataRole.UserRole)

        cursor = ui.connection.cursor()

        # Находим первого человека выбранной семьи.
        cursor.execute(
            """SELECT FIRST 1 PERSON_ID FROM PERSON 
            WHERE FAMILIES_ID = ? ORDER BY PERSON_ID""",
            (family_id,),
        )
        person = cursor.fetchone()

        # Если семья пустая создаём человека Я.
        if person is None:
            cursor.execute(
                """
                INSERT INTO PERSON (
                    FAMILIES_ID, FIRST_NAME, GENDER, IS_LIVING
                )
                VALUES (?, ?, ?, ?)
                RETURNING PERSON_ID
                """,
                (family_id, "Я", "U", 1),
            )
            person_id = cursor.fetchone()[0]
        else:
            person_id = person[0]

        ui.connection.commit()
        cursor.close()

        ui.family_id = family_id

        select_person(ui, person_id)
        draw_tree(ui)
        ui.tree_view.centerOn(ui.scene.itemsBoundingRect().center())
        window.setWindowTitle("Моя Родословная — " + item.text() )
        dialog.accept()

    def create_family():
        name, ok = QInputDialog.getText(
            dialog,
            "Создание семьи",
            "Название семьи:",
        )

        if not ok or not name:
            return

        cursor = ui.connection.cursor()

        try:
            cursor.execute(
                "INSERT INTO FAMILIES (NAME) VALUES (?)",
                (name,),
            )
            ui.connection.commit()

        except Exception as error:
            ui.connection.rollback()
            QMessageBox.warning(dialog, "Ошибка", str(error))

        finally:
            cursor.close()

        load_families()
        
    table.cellClicked.connect(open_family)

    families_ui.CreateFamily_button.clicked.connect(
        create_family
    )

    load_families()
    dialog.exec()


