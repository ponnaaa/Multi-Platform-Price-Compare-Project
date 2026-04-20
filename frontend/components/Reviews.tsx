import { Review } from "@/lib/types";

function Stars({ rating }: { rating: number }) {
  return <div className="text-4xl text-blaze">{"★".repeat(rating)}{"☆".repeat(5 - rating)}</div>;
}

export function Reviews({ reviews }: { reviews: Review[] }) {
  return (
    <section className="overflow-hidden border-2 border-line bg-white">
      <div className="flex border-b-2 border-line text-2xl font-black uppercase">
        <div className="bg-ink px-8 py-5 text-white">Reviews ({reviews.length})</div>
        <div className="px-8 py-5">Write a Review</div>
      </div>
      <div>
        {reviews.map((review) => (
          <div key={review.id} className="border-b border-[#d8d8d8] px-8 py-8">
            <div className="flex items-start justify-between gap-4">
              <div className="flex gap-4">
                <div className="flex h-12 w-12 items-center justify-center bg-electric text-2xl font-black text-white">
                  {review.author_name.charAt(0)}
                </div>
                <div>
                  <div className="text-3xl font-black">{review.author_name}</div>
                  <div className="mt-1 font-mono text-base uppercase tracking-[0.15em] text-[#5e6170]">
                    {review.created_at} {review.verified ? "✓ Verified" : ""}
                  </div>
                </div>
              </div>
              <Stars rating={review.rating} />
            </div>
            <div className="mt-4 text-4xl font-black">{review.title}</div>
            <p className="mt-3 max-w-[1100px] text-2xl leading-relaxed text-[#393939]">{review.body}</p>
          </div>
        ))}
      </div>
    </section>
  );
}
