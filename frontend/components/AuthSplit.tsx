"use client";

import Link from "next/link";
import { useRouter } from "next/navigation";
import { FormEvent, useState } from "react";

type AuthSplitProps = {
  mode: "login" | "signup";
};

const API_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";

export function AuthSplit({ mode }: AuthSplitProps) {
  const isLogin = mode === "login";
  const router = useRouter();

  const [fullName, setFullName] = useState("");
  const [email, setEmail] = useState(isLogin ? "demo@pricecompare.com" : "");
  const [password, setPassword] = useState(isLogin ? "demo1234" : "");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [success, setSuccess] = useState("");

  async function handleSubmit(e: FormEvent<HTMLFormElement>) {
    e.preventDefault();
    setError("");
    setSuccess("");
    setLoading(true);

    try {
      const endpoint = isLogin ? "/api/auth/login" : "/api/auth/signup";

      const payload = isLogin
        ? { email, password }
        : { full_name: fullName, email, password };

      const res = await fetch(`${API_URL}${endpoint}`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify(payload),
      });

      const data = await res.json();

      if (!res.ok) {
        throw new Error(data?.detail || "Something went wrong");
      }

      if (data?.access_token) {
        localStorage.setItem("token", data.access_token);
      }

      if (data?.user) {
        localStorage.setItem("user", JSON.stringify(data.user));
      }

      setSuccess(isLogin ? "Login successful" : "Account created successfully");
      window.dispatchEvent(new Event("storage"));
      setTimeout(() => {
        router.push("/");
        router.refresh();
      }, 800);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Request failed");
    } finally {
      setLoading(false);
    }
  }

  return (
    <section className="mx-auto grid min-h-[calc(100vh-82px)] max-w-[1700px] grid-cols-1 lg:grid-cols-2">
      <div className={isLogin ? "bg-electric text-white" : "border-r-2 border-line bg-paper"}>
        <div className="flex h-full flex-col justify-between p-12 lg:p-20">
          <div>
            <div className={`text-[clamp(2rem,2.8vw,3rem)] font-black uppercase ${isLogin ? "text-white" : "text-ink"}`}>
              Price/<span className="text-blaze">Compare</span>
            </div>
            <h1 className="hero-title mt-20 max-w-[520px] uppercase">
              {isLogin ? <>Welcome<br />Back.</> : <>Smart<br />Buyers<br />Save More.</>}
            </h1>
            <p className={`mt-8 max-w-[620px] text-2xl leading-relaxed ${isLogin ? "text-white/90" : "text-[#444]"}`}>
              {isLogin
                ? "Sign in to track prices, save favorites, and get alerted on drops across Amazon, Flipkart, and Meesho."
                : "Join and unlock favorites, price drop alerts, and personalized picks curated across the web."}
            </p>
          </div>
          <div className="kicker text-sm text-white/80">◇ {isLogin ? "Sign in to Price/Compare" : "New account"}</div>
        </div>
      </div>

      <div className={isLogin ? "bg-paper" : "bg-blaze text-white"}>
        <div className={`mx-auto flex h-full max-w-[720px] flex-col justify-center p-10 lg:p-20 ${isLogin ? "text-ink" : "text-white"}`}>
          <div className="kicker mb-4 text-base">◇ 0{isLogin ? "1" : "2"} / {isLogin ? "Sign In" : "Create Account"}</div>
          <h2 className="mb-10 text-[clamp(3rem,5vw,5rem)] font-black uppercase leading-none">
            {isLogin ? "Login" : "Join."}
          </h2>

          <form className="space-y-8" onSubmit={handleSubmit}>
            {!isLogin && (
              <div>
                <label className="mb-3 block text-lg uppercase tracking-[0.18em]">Full Name</label>
                <input
                  value={fullName}
                  onChange={(e) => setFullName(e.target.value)}
                  required
                  className="w-full border-2 border-line bg-transparent px-5 py-5 text-2xl outline-none"
                />
              </div>
            )}

            <div>
              <label className="mb-3 block text-lg uppercase tracking-[0.18em]">Email</label>
              <input
                type="email"
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                required
                className="w-full border-2 border-line bg-transparent px-5 py-5 text-2xl outline-none"
              />
            </div>

            <div>
              <label className="mb-3 block text-lg uppercase tracking-[0.18em]">
                Password {isLogin ? "" : "(Min 6)"}
              </label>
              <input
                type="password"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                minLength={6}
                required
                className="w-full border-2 border-line bg-transparent px-5 py-5 text-2xl outline-none"
              />
            </div>

            {error && (
              <div className={`text-lg font-semibold ${isLogin ? "text-red-600" : "text-white"}`}>
                {error}
              </div>
            )}

            {success && (
              <div className={`text-lg font-semibold ${isLogin ? "text-green-700" : "text-white"}`}>
                {success}
              </div>
            )}

            <button
              type="submit"
              disabled={loading}
              className={`w-full border-2 border-line px-6 py-5 text-2xl font-black uppercase ${
                isLogin ? "bg-ink text-white" : "bg-paper text-ink"
              } ${loading ? "opacity-70 cursor-not-allowed" : ""}`}
            >
              {loading ? "Please wait..." : isLogin ? "Sign In →" : "Create Account →"}
            </button>
          </form>

          <div className="mt-8 text-xl">
            {isLogin ? (
              <>No account? <Link href="/signup" className="font-black text-electric">Create one</Link></>
            ) : (
              <>Already have an account? <Link href="/login" className="font-black text-electric underline">Sign In</Link></>
            )}
          </div>

          {isLogin && (
            <div className="mt-5 font-mono text-base text-muted">
              Demo: demo@pricecompare.com / demo1234
            </div>
          )}
        </div>
      </div>
    </section>
  );
}