import Link from "next/link";
import { Product } from "@/lib/types";
import { formatCurrency } from "@/lib/utils";

export function DealsGrid({ products }: { products: Product[] }) {
  return (
    <section id="deals" className="mx-auto max-w-[1700px] px-6 py-10 lg:px-10 lg:py-14">
      <div className="mb-8 flex items-end justify-between">
        <div>
          <div className="kicker mb-2">◇ Section 01</div>
          <h2 className="section-title uppercase">
            Today&apos;s <span className="text-blaze">Top Deals</span>
          </h2>
        </div>
        <Link href="/?q=iphone" className="text-2xl font-black uppercase">View All →</Link>
      </div>

      <div className="grid gap-7 md:grid-cols-2 xl:grid-cols-4">
        {products.map((product) => (
          <Link key={product.id} href={`/product/${product.id}`} className="group overflow-hidden border-2 border-line bg-white">
            <div className="relative h-[390px] border-b-2 border-line bg-[#f4f4f4]">
              <div className="absolute left-3 top-3 z-10 bg-blaze px-4 py-2 text-xl font-black uppercase text-white">
                Save {formatCurrency(product.max_savings)}
              </div>
              <div className="absolute right-3 top-3 z-10 border-2 border-line bg-white px-3 py-2 text-sm uppercase">{product.brand}</div>
              <div
                className="h-full w-full bg-cover bg-center transition-transform duration-300 group-hover:scale-105"
                style={{ backgroundImage: `url(${product.image})` }}
              />
            </div>
            <div className="p-5">
              <div className="kicker text-sm">{product.category}</div>
              <div className="mt-3 min-h-[90px] text-2xl font-black leading-tight">{product.name}</div>
              <div className="mt-4 flex items-center gap-2 text-xl">
                <span className="text-blaze">★★★★☆</span>
                <span className="font-semibold">{product.rating.toFixed(1)}</span>
                <span className="ml-auto text-muted">({product.reviews_count})</span>
              </div>
              <div className="mt-4 border-t border-[#d3d3d3] pt-4">
                <div className="kicker text-sm">Lowest on {product.best_platform}</div>
                <div className="mt-2 text-5xl font-black text-electric">{formatCurrency(product.best_price)}</div>
              </div>
            </div>
          </Link>
        ))}
      </div>
    </section>
  );
}
