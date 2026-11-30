import Link from "next/link";
import { notFound } from "next/navigation";
import { products } from "../../data/products";

type ProductPageProps = {
  params: Promise<{ id: string }>;
};

export function generateStaticParams() {
  return products.map((product) => ({ id: String(product.id) }));
}

export default async function ProductPage({ params }: ProductPageProps) {
  const { id } = await params;
  const product = products.find((item) => item.id === Number(id));

  if (!product) {
    notFound();
  }

  return (
    <main>
      <p className="eyebrow">
        <Link href="/products">← Все товары</Link>
      </p>

      <article className="card card-wide">
        <div className="card-badges">
          <span className="badge badge-category">{product.category}</span>
          {product.isAvailable ? (
            <span className="badge badge-available">В наличии</span>
          ) : (
            <span className="badge badge-unavailable">Нет в наличии</span>
          )}
        </div>

        <h1>{product.name}</h1>
        <p className="card-description">{product.description}</p>
        <p className="card-price">
          {product.price.toLocaleString("ru-RU")} BYN
        </p>

        <dl className="details">
          <div>
            <dt>Идентификатор</dt>
            <dd>{product.id}</dd>
          </div>
          <div>
            <dt>Категория</dt>
            <dd>{product.category}</dd>
          </div>
          <div>
            <dt>Доступность</dt>
            <dd>{product.isAvailable ? "Да" : "Нет"}</dd>
          </div>
        </dl>
      </article>
    </main>
  );
}
