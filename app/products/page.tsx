import { Suspense } from "react";
import { headers } from "next/headers";
import ProductCard from "../components/ProductCard";
import type { Product } from "../data/products";

async function getProducts(): Promise<Product[]> {
  // Серверный fetch требует абсолютный адрес: собираем его из заголовков
  // текущего запроса, чтобы работать и локально, и на Render.
  const requestHeaders = await headers();
  const host = requestHeaders.get("host") ?? "localhost:3000";
  const protocol = requestHeaders.get("x-forwarded-proto") ?? "http";

  const response = await fetch(`${protocol}://${host}/api/products`, {
    cache: "no-store",
  });

  if (!response.ok) {
    throw new Error(`API вернул статус ${response.status}`);
  }

  return response.json();
}

async function ProductList() {
  const products = await getProducts();

  return (
    <div className="grid">
      {products.map((product) => (
        <ProductCard
          key={product.id}
          id={product.id}
          name={product.name}
          category={product.category}
          price={product.price}
          description={product.description}
          isAvailable={product.isAvailable}
        />
      ))}
    </div>
  );
}

export default function Products() {
  return (
    <main>
      <h1>Товары</h1>
      <p className="lead">
        Данные получены серверным компонентом из <code>/api/products</code>.
      </p>

      <Suspense fallback={<p className="lead">Загрузка товаров…</p>}>
        <ProductList />
      </Suspense>
    </main>
  );
}
