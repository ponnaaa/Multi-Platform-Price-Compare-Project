"use client";
import { Offer } from "@/lib/types";
import { cn, formatCurrency } from "@/lib/utils";
import { Heart } from "lucide-react";
import { addFavorite } from "@/lib/api";

const platformColor: Record<string, string> = {
  Flipkart: "bg-[#4393ff]",
  Amazon: "bg-[#ffb200]",
  Meesho: "bg-[#ff4bb8]",
};

export function ComparisonTable({
  offers,
  maxSavings,
  productId,
}: {
  offers: Offer[];
  maxSavings: number;
  productId: string;
}) {
  const best = [...offers].sort((a, b) => a.price - b.price)[0]?.platform;

async function handleFavorite(productId: string) {
  console.log("Clicked favorite:", productId);  // 👈 ADD THIS
  try {
    await addFavorite(productId);
    alert("Added to favorites ❤️");
  } catch (err) {
    alert("Login required or failed");
  }
}
  return (
    <section className="overflow-hidden border-2 border-line bg-white">
      <div className="flex items-center justify-between border-b-2 border-line bg-ink px-5 py-4 text-white">
        <h3 className="text-3xl font-black uppercase">Price Comparison</h3>
        <div className="bg-blaze px-4 py-2 text-xl font-black">Max Savings: {formatCurrency(maxSavings)}</div>
      </div>
      <div className="grid grid-cols-[2fr_1fr_1fr_1fr_1fr] border-b-2 border-line bg-paper px-5 py-4 text-sm font-bold uppercase tracking-[0.25em]">
        <div>Platform</div><div>Price</div><div>Discount</div><div>Delivery</div><div className="text-right">Buy</div>
      </div>
      {offers.map((offer) => (
        <div key={offer.platform} className={cn("grid grid-cols-[2fr_1fr_1fr_1fr_1fr] items-center border-b border-[#d4d4d4] px-5 py-7", offer.platform === best && "bg-[#eef0ff]") }>
          <div className="flex items-center gap-4 text-3xl font-black uppercase">
            <span className={cn("h-5 w-5 border border-line", platformColor[offer.platform])} />
            {offer.platform}
            {offer.platform === best && <span className="bg-[#2dd061] px-3 py-1 text-base text-white">Best</span>}
          </div>
          <div>
            <div className="text-5xl font-black">{formatCurrency(offer.price)}</div>
            <div className="mt-2 text-xl text-[#808080] line-through">{formatCurrency(offer.original_price)}</div>
          </div>
          <div className="text-4xl font-black text-blaze">{offer.discount_percent}% off</div>
          <div className="text-3xl text-[#14a54d]">✓ {offer.delivery}</div>
          <div className="flex justify-end gap-3 items-center">
            <button
              onClick={() => handleFavorite(productId)}
              className="p-3 border-2 border-line"
            >
              <Heart size={20} />
            </button>

            <a
              href={offer.buy_url}
              target="_blank"
              className="inline-flex border-2 border-line px-5 py-4 text-2xl font-black uppercase"
            >
              Visit ↗
            </a>
          </div>
          
        </div>
      ))}
    </section>
  );
}
