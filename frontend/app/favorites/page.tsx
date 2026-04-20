"use client";

import { useEffect, useState } from "react";

type Favorite = {
  id: string;
  title?: string;
  price?: number;
};

export default function FavoritesPage() {
  const [favorites, setFavorites] = useState<Favorite[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    async function fetchFavorites() {
      try {
        const userRaw = localStorage.getItem("user");
if (!userRaw) throw new Error("Login required");

const user = JSON.parse(userRaw);

const res = await fetch(
  `http://localhost:8000/api/favorites?email=${encodeURIComponent(user.email)}`
);

        
          
            
          
        

        const data = await res.json();
        setFavorites(Array.isArray(data) ? data : data.favorites || []);
      } catch (err) {
        console.error(err);
      } finally {
        setLoading(false);
      }
    }

    fetchFavorites();
  }, []);

  if (loading) return <p className="p-10 text-2xl">Loading...</p>;

  return (
    <main className="mx-auto max-w-[1200px] px-6 py-12">
      <h1 className="text-5xl font-black uppercase mb-8">Favorites</h1>

      {favorites.length === 0 ? (
        <p className="text-2xl">No favorites yet.</p>
      ) : (
        <div className="space-y-4">
          {favorites.map((item) => (
            <div key={item.id} className="border p-4 text-xl">
              {item.title || "Saved Product"} - ₹{item.price || "N/A"}
            </div>
          ))}
        </div>
      )}
    </main>
  );
}