import { DealsGrid } from "@/components/DealsGrid";
import { Hero } from "@/components/Hero";
import { Navbar } from "@/components/Navbar";
import { ComparisonTable } from "@/components/ComparisonTable";
import { PriceChart } from "@/components/PriceChart";
import { Recommendations } from "@/components/Recommendations";
import { Reviews } from "@/components/Reviews";
import { getFeaturedProducts, searchProducts } from "@/lib/api";

export default async function Home({ searchParams }: { searchParams?: { q?: string } }) {
  const query = searchParams?.q?.trim();
  const featured = await getFeaturedProducts();
  const results = query ? await searchProducts(query) : null;
  const primary = results?.products?.[0];

  return (
    <main className="min-h-screen bg-paper text-ink">
      <Navbar query={query || ""} />
      {!query && <Hero />}
      {query && primary ? (
        <section className="mx-auto max-w-[1700px] px-6 py-8 lg:px-10">
          <div className="mb-6">
            <div className="kicker mb-2">◇ Search Results</div>
            <h1 className="section-title uppercase">{results?.query}</h1>
          </div>
          <div className="mb-10 grid gap-8 xl:grid-cols-[1fr_1fr]">
            <ComparisonTable offers={primary.offers} maxSavings={primary.max_savings} />
            <PriceChart history={primary.history} />
          </div>
          <Reviews reviews={primary.reviews || []} />
          <Recommendations products={results?.products?.slice(1) || []} />
        </section>
      ) : null}
      <DealsGrid products={featured} />
    </main>
  );
}
