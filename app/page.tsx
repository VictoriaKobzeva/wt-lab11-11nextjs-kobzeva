import Link from "next/link";

export default function Home() {
  return (
    <main>
      <section className="hero">
        <p className="eyebrow">Лабораторная работа WT-11</p>
        <h1>Web-технологии</h1>
        <p className="lead">
          Обзорная работа по Next.js: разработка современных веб-приложений
          с использованием React и Next.js.
        </p>
        <div className="hero-actions">
          <Link className="button" href="/products">
            Перейти к товарам
          </Link>
          <Link className="button button-secondary" href="/about">
            О приложении
          </Link>
        </div>
      </section>

      <section className="features">
        <article className="feature">
          <h2>Маршрутизация</h2>
          <p>
            Каталог <code>app</code> превращает папки в адреса страниц:
            <code> app/about/page.tsx</code> — это <code>/about</code>.
          </p>
        </article>
        <article className="feature">
          <h2>Серверные компоненты</h2>
          <p>
            Страница товаров получает данные на сервере и отдаёт браузеру уже
            готовый HTML.
          </p>
        </article>
        <article className="feature">
          <h2>API внутри проекта</h2>
          <p>
            Маршрут <code>/api/products</code> возвращает JSON — frontend
            и backend живут в одном приложении.
          </p>
        </article>
      </section>
    </main>
  );
}
