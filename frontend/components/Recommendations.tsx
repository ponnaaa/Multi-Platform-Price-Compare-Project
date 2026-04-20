import Link from "next/link";
import { Product } from "@/lib/types";
import { formatCurrency } from "@/lib/utils";

export function Recommendations({ products }: { products: Product[] }) {
  return (
    <section className="mx-auto max-w-[1700px] px-6 py-8 lg:px-10">
      <div className="mb-6 flex items-end justify-between">
        <div>
          <div className="kicker mb-2">◇ Similar Picks</div>
          <h3 className="section-title uppercase">Recommended for You</h3>
        </div>
      </div>
      <div className="grid gap-6 md:grid-cols-2 xl:grid-cols-4">
        {products.map((product) => (
          <Link key={product.id} href={`/product/${product.id}`} className="border-2 border-line bg-white p-5 transition-transform hover:-translate-y-1">
            <div className="mb-5 h-60 border-2 border-line bg-cover bg-center" style={{ backgroundImage: `url(${product.image})` }} />
            <div className="text-lg uppercase text-muted">{product.category}</div>
            <div className="mt-2 min-h-[72px] text-2xl font-black leading-tight">{product.name}</div>
            <div className="mt-4 text-4xl font-black text-electric">{formatCurrency(product.best_price)}</div>
          </Link>
        ))}
      </div>
    </section>
  );
}
