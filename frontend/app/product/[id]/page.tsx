import { ComparisonTable } from "@/components/ComparisonTable";
import { Navbar } from "@/components/Navbar";
import { PriceChart } from "@/components/PriceChart";
import { Recommendations } from "@/components/Recommendations";
import { Reviews } from "@/components/Reviews";
import { getFeaturedProducts, getProduct } from "@/lib/api";
import { formatCurrency } from "@/lib/utils";

export default async function ProductPage({ params }: { params: { id: string } }) {
  const product = await getProduct(params.id);
  const featured = await getFeaturedProducts();

  return (
    <main className="min-h-screen bg-paper text-ink">
      <Navbar query={product.name} />
      <section className="mx-auto max-w-[1700px] px-6 py-8 lg:px-10">
        <div className="mb-8 grid gap-8 xl:grid-cols-[0.82fr_1.18fr]">
          <div className="border-2 border-line bg-white p-5">
            <div className="relative h-[520px] border-2 border-line bg-cover bg-center" style={{ backgroundImage: `url(${product.image})` }}>
              <div className="absolute left-4 top-4 bg-blaze px-5 py-3 text-2xl font-black text-white">Save {formatCurrency(product.max_savings)}</div>
            </div>
          </div>
          <div>
            <div className="kicker mb-2">◇ Product Detail</div>
            <h1 className="section-title uppercase">{product.name}</h1>
            <div className="mt-4 text-2xl uppercase text-muted">{product.category} · {product.brand}</div>
            <div className="mt-6 inline-flex items-center border-2 border-line bg-electric px-5 py-3 text-2xl font-black uppercase text-white">
              Best on {product.best_platform} · {formatCurrency(product.best_price)}
            </div>
            <p className="mt-8 max-w-[850px] text-2xl leading-relaxed text-[#414141]">
              Compare live offers across marketplaces, track price history, read verified reviews, and discover similar products — all from one screen.
            </p>
          </div>
        </div>

        <div className="grid gap-8 xl:grid-cols-[1fr_1fr]">
          <ComparisonTable offers={product.offers} maxSavings={product.max_savings} />
          <PriceChart history={product.history} />
        </div>
      </section>
      <section className="mx-auto max-w-[1700px] px-6 py-8 lg:px-10">
        <Reviews reviews={product.reviews || []} />
      </section>
      <Recommendations products={featured.filter((item) => item.id !== product.id).slice(0, 4)} />
    </main>
  );
}
