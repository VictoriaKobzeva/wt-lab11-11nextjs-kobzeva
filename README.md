# Лабораторная работа WT-11. Обзорная работа с Next.js

Проект: **wt-lab11-11nextjs-kobzeva**

Учебное веб-приложение на Next.js (App Router): страницы, маршрутизация,
переиспользуемый компонент, серверные компоненты и API-маршрут.

- **GitHub:** <https://github.com/VictoriaKobzeva/wt-lab11-11nextjs-kobzeva>
- **Демо на Render:** <https://wt-lab11-11nextjs-kobzeva.onrender.com>
- **Отчёт:** `wt-lab11-kobzeva.docx`
- **Node.js:** 22.23.5, Next.js 16.4.6, React 19.3.0

## Маршруты

| URL | Что показывает |
|---|---|
| `/` | Главная страница с навигацией |
| `/about` | О приложении |
| `/products` | Каталог товаров (серверный `fetch` из API) |
| `/products/1` … `/products/6` | Страница отдельного товара |
| `/contacts` | Контакты |
| `/api/products` | JSON со списком товаров |

## Структура проекта

```text
wt-lab11-11nextjs-kobzeva/
├── app/
│   ├── api/products/route.ts     # GET /api/products
│   ├── components/ProductCard.tsx
│   ├── data/products.ts          # данные товаров
│   ├── products/page.tsx         # каталог
│   ├── products/[id]/page.tsx    # карточка товара
│   ├── about/page.tsx
│   ├── contacts/page.tsx
│   ├── globals.css
│   ├── layout.tsx
│   └── page.tsx
├── docs/
│   ├── build_report.py
│   └── img/
├── public/
├── package.json
├── render.yaml
└── tsconfig.json
```

## Как это работает

- **App Router:** структура каталогов `app` задаёт адреса страниц. Файл
  `app/about/page.tsx` соответствует `/about`, а `app/products/[id]/page.tsx` —
  динамическому маршруту `/products/1`.
- **Компонент:** `ProductCard` принимает `name`, `category`, `price`,
  `description`, `isAvailable` и выводит карточку с бейджами и кнопкой.
- **Серверный компонент:** страница `/products` получает данные через `fetch`
  к `/api/products` на сервере и отдаёт браузеру готовый HTML. Абсолютный адрес
  собирается из заголовков `host` и `x-forwarded-proto`, поэтому одинаково
  работает локально и на Render. Данные обёрнуты в `<Suspense>` — Next.js 16
  стримит страницу и показывает заглушку до загрузки.
- **API-маршрут:** `app/api/products/route.ts` экспортирует `GET`, который
  возвращает `Response.json(products)`.

## Локальный запуск

```bash
npm install
npm run dev
```

Приложение откроется на <http://localhost:3000>.

Проверка production-сборки:

```bash
npm run build
npm start
```

## Публикация на Render

Web Service (Runtime: Node):

- Build Command: `npm install && npm run build`
- Start Command: `npm start`
- Health Check Path: `/`
- Переменные окружения: `NODE_VERSION=22.23.5`, `NEXT_TELEMETRY_DISABLED=1`
