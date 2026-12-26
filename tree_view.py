from PySide6.QtCore import Qt
from PySide6.QtGui import QColor, QPen
from PySide6.QtWidgets import QPushButton
from tree_layout import layout_tree, CARD_W, CARD_H

CARD_COLORS = {'M': 'lightblue', 'F': 'pink', 'U': 'lightgray'}

def card_style(gender, selected):
    color = CARD_COLORS.get(gender, 'lightgray')
    if selected:
        border = '3px solid black'
    else:
        border = '1px solid black'
    return ('background-color: ' + color + '; color: black; '
            'border: ' + border + '; border-radius: 8px;')

def line_pen(kind):
    if kind == 'married':
        return QPen(QColor('black'), 4)
    if kind == 'partner':
        return QPen(QColor('black'), 1)
    return QPen(QColor('black'), 2)                                 # child и всё остальное 

def render_tree(ui, people, marriages, select_callback):
    ui.scene.clear()
    ui.tree_buttons = {}
    ui.tree_genders = {}

    positions, lines = layout_tree(people, marriages)
    ui.tree_positions = positions

    for kind, start, end in lines:
        ui.scene.addLine(start[0], start[1], end[0], end[1], line_pen(kind))

    for person_id, name, surname, _, _, gender in people:     
        button = QPushButton(f'{name or ""} {surname or ""}')            
        button.setFixedSize(CARD_W, CARD_H)            
        button.setStyleSheet(card_style(gender, person_id == ui.person_id))
        
        button.clicked.connect(lambda checked=False, number=person_id: select_callback(ui, number))
        card = ui.scene.addWidget(button)              # кладём кнопку на сцену
        x, y = positions[person_id]                    
        card.setPos(x - CARD_W / 2, y - CARD_H / 2)    
        ui.tree_buttons[person_id] = button            # запоминаем кнопку
        ui.tree_genders[person_id] = gender            # и пол 

    rect = ui.scene.itemsBoundingRect()                      
    ui.scene.setSceneRect(rect)                      
