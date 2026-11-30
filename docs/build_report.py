#!/usr/bin/env python3
"""Сборка отчёта по лабораторной работе WT-11 в формате DOCX."""

import json
from pathlib import Path

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

ROOT = Path(__file__).resolve().parent.parent
IMG = ROOT / "docs" / "img"
OUT = ROOT / "wt-lab11-kobzeva.docx"

APP_PAGE = (ROOT / "app" / "page.tsx").read_text(encoding="utf-8")
PRODUCTS_PAGE = (ROOT / "app" / "products" / "page.tsx").read_text(encoding="utf-8")
PRODUCT_PAGE = (ROOT / "app" / "products" / "[id]" / "page.tsx").read_text(encoding="utf-8")
CARD = (ROOT / "app" / "components" / "ProductCard.tsx").read_text(encoding="utf-8")
API_ROUTE = (ROOT / "app" / "api" / "products" / "route.ts").read_text(encoding="utf-8")
LAYOUT = (ROOT / "app" / "layout.tsx").read_text(encoding="utf-8")
PKG_JSON = (ROOT / "package.json").read_text(encoding="utf-8")
DATA_TS = (ROOT / "app" / "data" / "products.ts").read_text(encoding="utf-8")

DARK = RGBColor(0x1F, 0x38, 0x64)
MID = RGBColor(0x2E, 0x54, 0x96)
GREY = RGBColor(0x59, 0x59, 0x59)
CODE_BG = "F3F5F8"
HEAD_BG = "DCE6F1"

doc = Document()

section = doc.sections[0]
section.page_width = Cm(21)
section.page_height = Cm(29.7)
section.top_margin = Cm(2)
section.bottom_margin = Cm(2)
section.left_margin = Cm(2.5)
section.right_margin = Cm(1.5)

normal = doc.styles["Normal"]
normal.font.name = "Times New Roman"
normal.font.size = Pt(12)
normal.element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
normal.paragraph_format.line_spacing = 1.15
normal.paragraph_format.space_after = Pt(4)

for name, size, color in (("Heading 1", 16, DARK), ("Heading 2", 13, MID)):
    st = doc.styles[name]
    st.font.name = "Times New Roman"
    st.element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
    st.font.size = Pt(size)
    st.font.bold = True
    st.font.color.rgb = color
    st.paragraph_format.space_before = Pt(14 if size == 16 else 10)
    st.paragraph_format.space_after = Pt(6)
    st.paragraph_format.keep_with_next = True


def shade(paragraph, fill):
    pPr = paragraph._p.get_or_add_pPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill)
    pPr.append(shd)


def borders(paragraph, color="D0D7E2"):
    pPr = paragraph._p.get_or_add_pPr()
    pBdr = OxmlElement("w:pBdr")
    for edge in ("top", "left", "bottom", "right"):
        el = OxmlElement(f"w:{edge}")
        el.set(qn("w:val"), "single")
        el.set(qn("w:sz"), "6")
        el.set(qn("w:space"), "4")
        el.set(qn("w:color"), color)
        pBdr.append(el)
    pPr.append(pBdr)


def code(text, size=8.2):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_before = Pt(2)
    pf.space_after = Pt(8)
    pf.left_indent = Cm(0.25)
    pf.right_indent = Cm(0.1)
    pf.line_spacing = 1.0
    shade(p, CODE_BG)
    borders(p)
    run = p.add_run(text.rstrip())
    run.font.name = "Consolas"
    run._element.rPr.rFonts.set(qn("w:eastAsia"), "Consolas")
    run.font.size = Pt(size)
    return p


def para(text="", bold=False, italic=False, align=None, size=None, color=None,
         space_after=None):
    p = doc.add_paragraph()
    if align is not None:
        p.alignment = align
    if space_after is not None:
        p.paragraph_format.space_after = Pt(space_after)
    run = p.add_run(text)
    run.bold = bold
    run.italic = italic
    if size:
        run.font.size = Pt(size)
    if color:
        run.font.color.rgb = color
    return p


def bullets(items):
    for item in items:
        p = doc.add_paragraph(style="List Bullet")
        p.paragraph_format.space_after = Pt(2)
        p.add_run(item)


def image(name, width=15.4, cap=None):
    path = IMG / name
    if not path.exists():
        para(f"[Скриншот {name} не найден]", italic=True, color=GREY)
        return False
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(10)
    p.paragraph_format.keep_together = True
    p.add_run().add_picture(str(path), width=Cm(width))
    if cap:
        p.add_run().add_break()
        run = p.add_run(cap)
        run.italic = True
        run.font.size = Pt(9.5)
        run.font.color.rgb = GREY
    return True


def table(headers, rows, widths=None, font=10):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    hdr = t.rows[0].cells
    for i, h in enumerate(headers):
        hdr[i].text = ""
        p = hdr[i].paragraphs[0]
        run = p.add_run(h)
        run.bold = True
        run.font.size = Pt(font)
        shade(p, HEAD_BG)
    for row in rows:
        cells = t.add_row().cells
        for i, value in enumerate(row):
            cells[i].text = ""
            p = cells[i].paragraphs[0]
            run = p.add_run(str(value))
            run.font.size = Pt(font)
    if widths:
        for row in t.rows:
            for i, w in enumerate(widths):
                row.cells[i].width = Cm(w)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return t


def add_page_numbers():
    footer = doc.sections[0].footer
    p = footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run()
    fld = OxmlElement("w:fldSimple")
    fld.set(qn("w:instr"), "PAGE")
    run._r.addnext(fld)


# ---------- титульная страница ----------
for _ in range(4):
    doc.add_paragraph()

para("Лабораторная работа WT-11", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER,
     size=16, color=MID, space_after=12)
para("Обзорная работа с Next.js", bold=True,
     align=WD_ALIGN_PARAGRAPH.CENTER, size=24, color=DARK, space_after=24)
para("Дисциплина: Web-технологии", align=WD_ALIGN_PARAGRAPH.CENTER,
     size=13, space_after=2)
para("Проект: wt-lab11-11nextjs-kobzeva", align=WD_ALIGN_PARAGRAPH.CENTER,
     size=13, space_after=2)
para("Выполнила: Кобзева Виктория, группа УИР-1", align=WD_ALIGN_PARAGRAPH.CENTER,
     size=13, space_after=2)
para("Дата: 30 ноября 2026 г.", align=WD_ALIGN_PARAGRAPH.CENTER,
     size=13, space_after=2)
para("GitHub: github.com/VictoriaKobzeva/wt-lab11-11nextjs-kobzeva",
     align=WD_ALIGN_PARAGRAPH.CENTER, size=12, color=MID, space_after=2)
para("Демо: wt-lab11-11nextjs-kobzeva.onrender.com",
     align=WD_ALIGN_PARAGRAPH.CENTER, size=12, color=MID)

doc.add_page_break()

# ---------- 1. Цель ----------
doc.add_heading("1. Цель работы", level=1)
para("Познакомиться с фреймворком Next.js и его основными возможностями для "
     "разработки современных веб-приложений: маршрутизацией, серверными "
     "компонентами, переиспользуемыми компонентами интерфейса и API-маршрутами.")
bullets([
    "установить и настроить среду разработки Next.js;",
    "создать проект и изучить его структуру;",
    "создать несколько страниц и настроить маршрутизацию;",
    "создать компонент интерфейса;",
    "получить данные на стороне сервера;",
    "реализовать простой API-маршрут;",
    "проверить работу приложения и опубликовать его в GitHub.",
])

doc.add_heading("2. Версия Node.js и инструменты", level=1)
table(
    ["Компонент", "Версия"],
    [
        ["Node.js", "v22.23.5"],
        ["npm", "10.9.9"],
        ["Next.js", "16.4.6 (App Router, Turbopack)"],
        ["React / React DOM", "19.3.0"],
        ["TypeScript", "5.x"],
        ["ОС разработки", "macOS 26.6.2 (Apple Silicon)"],
    ],
    widths=[6.5, 9],
)

# ---------- 3. Структура ----------
doc.add_heading("3. Структура проекта", level=1)
code(
    """wt-lab11-11nextjs-kobzeva/
├── app/
│   ├── api/products/route.ts     # GET /api/products
│   ├── components/ProductCard.tsx
│   ├── data/products.ts          # данные товаров
│   ├── products/page.tsx         # каталог /products
│   ├── products/[id]/page.tsx    # /products/1 … /products/6
│   ├── about/page.tsx            # /about
│   ├── contacts/page.tsx         # /contacts
│   ├── globals.css
│   ├── layout.tsx                # общий макет и навигация
│   └── page.tsx                  # главная /
├── docs/
│   ├── build_report.py
│   └── img/
├── public/
├── package.json
├── package-lock.json
├── render.yaml
├── tsconfig.json
└── next.config.ts"""
)
para("Каталог app задаёт маршруты: папка = сегмент адреса, файл page.tsx = "
     "страница. Файл layout.tsx описывает общий макет с шапкой, навигацией "
     "и подвалом, а route.ts — серверный обработчик HTTP-запроса.")

doc.add_page_break()

# ---------- 4. package.json ----------
doc.add_heading("4. package.json", level=1)
code(PKG_JSON)

# ---------- 5. Главная ----------
doc.add_heading("5. Код главной страницы", level=1)
para("Главная страница — серверный компонент. Навигация выполняется "
     "компонентом Link из next/link: он переходит между страницами без полной "
     "перезагрузки.")
code(APP_PAGE)

doc.add_page_break()

# ---------- 6. /products ----------
doc.add_heading("6. Страница /products", level=1)
para("Страница получает данные серверным fetch из собственного API. "
     "Абсолютный адрес собирается из заголовков текущего запроса, поэтому "
     "код одинаково работает локально и на Render. Так как Next.js 16 "
     "использует Cache Components, динамические данные обёрнуты в Suspense — "
     "браузер сразу получает каркас страницы, а список товаров догружается "
     "потоком.")
code(PRODUCTS_PAGE)

doc.add_heading("7. Компонент ProductCard", level=1)
para("Компонент принимает данные через props и отвечает только за отображение "
     "одной карточки: категорию, описание, цену, признак наличия и кнопку "
     "перехода к подробностям. Это дополнительное задание, вариант 1.")
code(CARD)

doc.add_page_break()

# ---------- 8. API ----------
doc.add_heading("8. API-маршрут /api/products", level=1)
para("Файл route.ts экспортирует асинхронную функцию GET и возвращает JSON. "
     "Next.js сам сопоставляет этот файл с адресом /api/products.")
code(API_ROUTE)
para("Данные хранятся в app/data/products.ts и используются и API-маршрутом, "
     "и страницей отдельного товара — единый источник данных:")
code(DATA_TS)

# ---------- 9. Скриншоты ----------
doc.add_heading("9. Результаты работы", level=1)
doc.add_heading("9.1. Главная страница", level=2)
image("home.png", 12.5, "Рис. 1. Главная страница приложения")

doc.add_heading("9.2. Страница /about", level=2)
image("about.png", 12.5, "Рис. 2. Страница «О приложении»")

doc.add_heading("9.3. Страница /products", level=2)
image("products.png", 13.5, "Рис. 3. Каталог товаров, полученный из API")

doc.add_heading("9.4. Страница отдельного товара", level=2)
para("Дополнительное задание, вариант 3 — динамический маршрут "
     "/products/[id].")
image("product-1.png", 14, "Рис. 4. Страница /products/1")

doc.add_page_break()

doc.add_heading("9.5. Ответ /api/products", level=2)
para("Маршрут возвращает JSON-массив товаров:")
image("api-products.png", 13.5, "Рис. 5. Ответ GET /api/products")

# ---------- 10. Публикация ----------
doc.add_heading("10. Публикация в GitHub и Render", level=1)
table(
    ["Параметр", "Значение"],
    [
        ["GitHub", "github.com/VictoriaKobzeva/wt-lab11-11nextjs-kobzeva"],
        ["Render", "wt-lab11-11nextjs-kobzeva.onrender.com"],
        ["Тип сервиса", "Web Service, Runtime: Node"],
        ["Build Command", "npm install && npm run build"],
        ["Start Command", "npm start"],
        ["Health Check Path", "/"],
    ],
    widths=[5.4, 10.2],
)
para("После публикации проверены все маршруты: /, /about, /products, "
     "/products/1, /contacts и /api/products отвечают кодом 200, каталог "
     "отображает товары, а несуществующий /products/999 возвращает 404.")
image("live-products.png", 13.5, "Рис. 6. Страница /products на Render")

# ---------- 11. Доп. задание ----------
doc.add_heading("11. Дополнительные задания", level=1)
para("Выполнены все три варианта дополнительного задания:")
bullets([
    "вариант 1 — ProductCard дополнен категорией, описанием, признаком "
    "доступности и кнопкой «Подробнее»;",
    "вариант 2 — создана страница /contacts с адресом, телефоном и почтой;",
    "вариант 3 — создан динамический маршрут /products/[id] со страницей "
    "отдельного товара.",
])

# ---------- 12. Выводы ----------
doc.add_heading("12. Выводы", level=1)
para("В ходе работы создано приложение Next.js с App Router: несколько "
     "страниц и общий макет с навигацией, переиспользуемый компонент карточки "
     "товара, серверный компонент, получающий данные через fetch, и "
     "API-маршрут, возвращающий JSON. Приложение собрано в production-режиме, "
     "опубликовано на GitHub и Render и проверено по всем маршрутам.")

add_page_numbers()
doc.save(OUT)
print(f"Отчёт сохранён: {OUT}")
