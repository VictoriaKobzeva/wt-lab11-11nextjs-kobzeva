import type { Metadata } from "next";

export const metadata: Metadata = {
  title: "Контакты — WT-11",
};

export default function Contacts() {
  return (
    <main>
      <h1>Контакты</h1>
      <p className="lead">
        Связаться с автором учебного проекта.
      </p>

      <dl className="details">
        <div>
          <dt>Адрес</dt>
          <dd>г. Минск, ул. Учебная, 1</dd>
        </div>
        <div>
          <dt>Телефон</dt>
          <dd>+375 (29) 000-00-00</dd>
        </div>
        <div>
          <dt>Электронная почта</dt>
          <dd>student@example.com</dd>
        </div>
      </dl>
    </main>
  );
}
