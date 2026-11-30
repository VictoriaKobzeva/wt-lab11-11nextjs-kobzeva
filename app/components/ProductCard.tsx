import Link from "next/link";

type ProductCardProps = {
  id: number;
  name: string;
  category: string;
  price: number;
  description: string;
  isAvailable: boolean;
};

export default function ProductCard({
  id,
  name,
  category,
  price,
  description,
  isAvailable,
}: ProductCardProps) {
  return (
    <article className="card">
      <div className="card-badges">
        <span className="badge badge-category">{category}</span>
        {isAvailable ? (
          <span className="badge badge-available">В наличии</span>
        ) : (
          <span className="badge badge-unavailable">Нет в наличии</span>
        )}
      </div>

      <h2>{name}</h2>
      <p className="card-description">{description}</p>
      <p className="card-price">{price.toLocaleString("ru-RU")} BYN</p>

      <Link className="button" href={`/products/${id}`}>
        Подробнее
      </Link>
    </article>
  );
}
