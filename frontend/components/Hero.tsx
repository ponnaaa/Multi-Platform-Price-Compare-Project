import Link from "next/link";

export function Hero() {
  return (
    <section className="mx-auto grid max-w-[1700px] grid-cols-1 border-b-2 border-line lg:grid-cols-[1.15fr_0.85fr]">
      <div className="px-8 py-16 lg:px-16 lg:py-20">
        <div className="mb-10 inline-flex items-center gap-3 border-2 border-line bg-white px-4 py-3 text-lg uppercase tracking-[0.22em]">
          <span className="h-3 w-3 bg-[#45c460]" /> Live across Amazon · Flipkart · Meesho
        </div>
        <h1 className="hero-title max-w-[850px] uppercase">
          Stop Overpaying. <span className="text-electric">Start</span> <span className="bg-blaze px-3 text-white">Comparing.</span>
        </h1>
        <p className="mt-8 max-w-[800px] text-2xl leading-relaxed text-[#4f4f4f] lg:text-[2rem]">
          One search. Three marketplaces. Full price history, verified reviews, and smart recommendations — all in seconds.
        </p>
        <div className="mt-10 flex flex-wrap gap-4">
          <Link href="/?q=iphone" className="border-2 border-line bg-electric px-8 py-5 text-2xl font-black uppercase text-white shadow-block">
            Try a Search →
          </Link>
          <Link href="#deals" className="border-2 border-line bg-white px-8 py-5 text-2xl font-black uppercase">
            Browse Categories
          </Link>
        </div>
      </div>
      <div className="relative border-l-2 border-line bg-electric px-8 py-8 lg:px-12 lg:py-12">
        <div className="absolute right-14 top-10 rotate-[3deg] border-2 border-line bg-blaze px-6 py-3 text-3xl font-black text-white">-38%</div>
        <div className="h-full min-h-[420px] border-2 border-line bg-[radial-gradient(circle_at_30%_20%,#ff6b6b,transparent_30%),radial-gradient(circle_at_80%_60%,#1f3cff,transparent_26%),linear-gradient(135deg,#e00022,#ff4a0a)] shadow-block" />
      </div>
    </section>
  );
}
