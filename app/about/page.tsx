import type { Metadata } from "next";

export const metadata: Metadata = {
  title: "О приложении — WT-11",
};

export default function About() {
  return (
    <main>
      <h1>О приложении</h1>
      <p className="lead">
        Это учебное приложение по дисциплине «Web-технологии».
      </p>
      <p>
        Приложение разработано с использованием Next.js и React. В нём
        показаны основные возможности фреймворка: файловая маршрутизация
        App Router, серверные компоненты, переиспользуемые компоненты
        интерфейса и API-маршруты.
      </p>

      <h2>Что реализовано</h2>
      <ul className="list">
        <li>главная страница и навигация между разделами;</li>
        <li>страница «О приложении»;</li>
        <li>каталог товаров с карточками;</li>
        <li>страница отдельного товара по адресу /products/[id];</li>
        <li>API-маршрут /api/products, возвращающий JSON;</li>
        <li>страница контактов.</li>
      </ul>

      <h2>Технологии</h2>
      <ul className="list">
        <li>Node.js 22 и npm;</li>
        <li>Next.js 16 (App Router);</li>
        <li>React 19 и TypeScript;</li>
        <li>Git и GitHub.</li>
      </ul>
    </main>
  );
}
