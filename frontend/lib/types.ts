export type Offer = {
  platform: string;
  price: number;
  original_price: number;
  discount_percent: number;
  delivery: string;
  buy_url: string;
};

export type HistoryPoint = {
  date: string;
  amazon: number;
  flipkart: number;
  meesho: number;
};

export type Review = {
  id: string;
  author_name: string;
  rating: number;
  title: string;
  body: string;
  verified: boolean;
  created_at: string;
};

export type Product = {
  id: string;
  name: string;
  brand: string;
  category: string;
  image: string;
  best_platform: string;
  best_price: number;
  max_savings: number;
  offers: Offer[];
  history: HistoryPoint[];
  rating: number;
  reviews_count: number;
  reviews?: Review[];
};

export type SearchResponse = {
  query: string;
  products: Product[];
};
