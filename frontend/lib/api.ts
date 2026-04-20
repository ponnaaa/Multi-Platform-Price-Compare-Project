import { Product, SearchResponse } from "@/lib/types";

const API_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";

async function fetchJson<T>(path: string): Promise<T> {
  const res = await fetch(`${API_URL}${path}`, { next: { revalidate: 0 } });
  if (!res.ok) {
    throw new Error(`Request failed: ${res.status}`);
  }
  return res.json();
}

export async function searchProducts(query: string): Promise<SearchResponse> {
  return fetchJson<SearchResponse>(`/api/search?q=${encodeURIComponent(query)}`);
}

export async function getFeaturedProducts(): Promise<Product[]> {
  return fetchJson<Product[]>(`/api/products/featured`);
}

export async function getProduct(productId: string): Promise<Product> {
  return fetchJson<Product>(`/api/products/${productId}`);
}


export async function signup(full_name: string, email: string, password: string) {
  const res = await fetch(`${API_URL}/api/auth/signup`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ full_name, email, password }),
  });

  if (!res.ok) throw new Error("Signup failed");
  return res.json();
}

export async function login(email: string, password: string) {
  const res = await fetch(`${API_URL}/api/auth/login`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ email, password }),
  });

  if (!res.ok) throw new Error("Login failed");
  return res.json();
}
export async function addFavorite(productId: string) {
  const userRaw = localStorage.getItem("user");
  if (!userRaw) throw new Error("Login required");

  const user = JSON.parse(userRaw);

  const res = await fetch("http://localhost:8000/api/favorites", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({
      email: user.email,
      product_id: productId,
    }),
  });

  if (!res.ok) throw new Error("Failed to save favorite");
  return res.json();
}