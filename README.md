# 🌳 Моя Родословная

Настольное приложение для ведения родословной с графическим представлением семейного дерева и хранением данных в реляционной базе данных. Аналог — [Family Echo](https://www.familyecho.com/).

## ✨ Возможности

- **Управление деревьями** — создание, переименование, удаление и выбор нескольких семейных деревьев.
- **Графическое дерево** — визуализация родственных и супружеских связей с автоматической раскладкой (Graphviz).
- **Редактирование персон** — добавление, изменение и удаление людей, установление и удаление родственных связей.
- **Родственники** — добавление родителей, партнёра / бывшего партнёра, брата / сестры, ребёнка.
- **Поиск** — поиск человека по дереву с перемещением к найденному.
- **Расчёт родства** — определение степени родства между выбранными персонами.
- **Карточка человека** — личные данные, контакты и биография выбранного человека.
- **Масштабирование** — изменение масштаба дерева кнопками `+` / `−`.
- **Экспорт в PDF** — сохранение дерева для печати.
- **Хранение данных** — реляционная база данных Firebird / RED Database.

## 🧰 Стек технологий

| Компонент | Технология |
|---|---|
| Язык | Python 3 |
| GUI | PySide6 (Qt 6) |
| Раскладка дерева | Graphviz |
| База данных | Firebird / RED Database (`fdb`) |
| Экспорт | QtPrintSupport (PDF) |

## 📦 Установка и запуск

### 1. Клонировать репозиторий

```bash
git clone https://github.com/ВАШ-ЛОГИН/family-tree.git
cd family-tree
```

### 2. Создать виртуальное окружение и установить зависимости

```bash
python -m venv .venv
source .venv/bin/activate      # Linux / macOS
# .venv\Scripts\activate       # Windows

pip install PySide6 fdb graphviz
```

### 3. Установить Graphviz (системный пакет)

```bash
sudo dnf install graphviz      # РЕД ОС / Fedora
# sudo apt install graphviz    # Debian / Ubuntu
```

### 4. Подготовить базу данных

- Установить Firebird / RED Database.
- Создать базу данных `database.fdb` в папке `app/database/`.
- Выполнить скрипт `base.txt` (через `isql` или любую утилиту администрирования Firebird):

```bash
isql -user SYSDBA -password masterkey localhost/3050:/путь/к/app/database/database.fdb -i base.txt
```

- Убедиться, что в `app/database.py` указан правильный путь и параметры подключения.

### 5. Запустить

```bash
cd app
python main.py
```

## 🗂️ Структура проекта

```
family-tree/
├── app/
│   ├── main.py                 # точка входа
│   ├── database.py             # подключение к БД
│   ├── functions.py            # основная логика
│   ├── family_dialog.py        # окно управления деревьями
│   ├── partners.py             # работа с партнёрами
│   ├── relationships.py        # расчёт родства
│   ├── tree_layout.py          # раскладка дерева (Graphviz)
│   ├── tree_view.py            # отрисовка карточек и линий
│   ├── families.ui             # форма списка деревьев
│   ├── main_window.ui          # главное окно
│   └── database/
│       └── database.fdb        # файл базы данных
├── base.txt                    # SQL-скрипт создания схемы БД
├── README.md
└── .gitignore
```

## 🗄️ Схема базы данных

СУБД: **Firebird / RED Database**, SQL Dialect 3.  
Скрипт создания схемы — `base.txt`.

### `FAMILIES` — семейные деревья

| Поле | Тип | Ограничения | Описание |
|---|---|---|---|
| `FAMILIES_ID` | INTEGER | PK, IDENTITY | Идентификатор дерева |
| `NAME` | VARCHAR(150) | NOT NULL, UNIQUE | Название дерева |
| `CREATED` | TIMESTAMP | NOT NULL, DEFAULT CURRENT_TIMESTAMP | Дата создания |

### `PERSON` — люди

| Поле | Тип | Ограничения | Описание |
|---|---|---|---|
| `PERSON_ID` | INTEGER | PK, IDENTITY | Идентификатор человека |
| `FAMILIES_ID` | INTEGER | NOT NULL, FK → `FAMILIES` (CASCADE) | Дерево, к которому относится человек |
| `LAST_NAME` | VARCHAR(100) | | Фамилия |
| `FIRST_NAME` | VARCHAR(100) | NOT NULL | Имя |
| `MIDDLE_NAME` | VARCHAR(100) | | Отчество |
| `GENDER` | CHAR(1) | NOT NULL, DEFAULT `'U'`, CHECK IN (`M`,`F`,`U`) | Пол |
| `BIRTH_DATE` | DATE | | Дата рождения |
| `DEATH_DATE` | DATE | | Дата смерти |
| `IS_LIVING` | SMALLINT | NOT NULL, DEFAULT `1`, CHECK IN (`0`,`1`) | `1` — жив, `0` — умер |
| `PHONE` | VARCHAR(30) | | Телефон |
| `EMAIL` | VARCHAR(150) | | Почта |
| `ADDRESS` | VARCHAR(500) | | Адрес |
| `BIOGRAPHY` | BLOB SUB_TYPE TEXT | | Биография |
| `FATHER_ID` | INTEGER | FK → `PERSON` (SET NULL) | Ссылка на отца |
| `MOTHER_ID` | INTEGER | FK → `PERSON` (SET NULL) | Ссылка на мать |

### `MARRIAGE` — супружеские связи

| Поле | Тип | Ограничения | Описание |
|---|---|---|---|
| `MARRIAGE_ID` | INTEGER | PK, IDENTITY | Идентификатор брака |
| `HUSBAND_ID` | INTEGER | NOT NULL, FK → `PERSON` (CASCADE) | Муж |
| `WIFE_ID` | INTEGER | NOT NULL, FK → `PERSON` (CASCADE) | Жена |
| `IS_ACTIVE` | SMALLINT | NOT NULL, DEFAULT `1`, CHECK IN (`0`,`1`) | `1` — активен, `0` — завершён |

Дополнительные ограничения:

- `UQ_FAMILIES_NAME` — уникальность названия дерева;
- `UQ_MARRIAGE_PAIR` — уникальность пары `(HUSBAND_ID, WIFE_ID)`;
- `CHK_MARRIAGE_DIFFERENT` — муж и жена не могут быть одним и тем же человеком;
- `CHK_PERSON_GENDER` — пол только `M`, `F` или `U`;
- `CHK_PERSON_LIVING` и `CHK_MARRIAGE_ACTIVE` — значения только `0` или `1`;
- при удалении дерева каскадно удаляются его люди и их браки (`ON DELETE CASCADE`);
- при удалении человека у его детей ссылки `FATHER_ID` / `MOTHER_ID` обнуляются (`ON DELETE SET NULL`).

## 📄 Лицензия

Учебный проект. Свободное использование и модификация.

## 👤 Автор

- **Галкин Сергей** — разработка
- Научный руководитель — **Роман Александрович**