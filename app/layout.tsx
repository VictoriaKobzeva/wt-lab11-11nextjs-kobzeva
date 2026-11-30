import type { Metadata } from "next";
import Link from "next/link";
import "./globals.css";

export const metadata: Metadata = {
  title: "WT-11 — обзорная работа по Next.js",
  description:
    "Учебное приложение по дисциплине «Web-технологии»: Next.js, App Router, серверные компоненты и API-маршруты.",
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="ru">
      <body>
        <header className="site-header">
          <Link className="brand" href="/">
            🏠 Web-технологии
          </Link>
          <nav className="site-nav">
            <Link href="/">Главная</Link>
            <Link href="/about">О приложении</Link>
            <Link href="/products">Товары</Link>
            <Link href="/contacts">Контакты</Link>
          </nav>
        </header>

        <div className="container">{children}</div>

        <footer className="site-footer">
          © 2026 — Кобзева Виктория, УИР-1 · Лабораторная работа WT-11
        </footer>
      </body>
    </html>
  );
}
