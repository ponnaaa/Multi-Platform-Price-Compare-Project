"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import { getUser, logout, StoredUser } from "@/lib/auth";
import { useRouter } from "next/navigation";

export function NavbarAuth() {
  const [user, setUser] = useState<StoredUser | null>(null);
  const router = useRouter();

  useEffect(() => {
    setUser(getUser());

    const onStorage = () => {
      setUser(getUser());
    };

    window.addEventListener("storage", onStorage);
    return () => window.removeEventListener("storage", onStorage);
  }, []);

  function handleLogout() {
    logout();
    setUser(null);
    router.push("/login");
    router.refresh();
  }

  if (!user) {
    return (
      <div className="flex items-center gap-3">
        <Link href="/login" className="border-2 border-black px-4 py-2 font-bold uppercase">
          Login
        </Link>
        <Link href="/signup" className="bg-[#ff5a1f] px-4 py-2 font-bold uppercase text-white">
          Sign Up
        </Link>
      </div>
    );
  }

  return (
    <div className="flex items-center gap-3">
      <div className="text-sm font-semibold">
        Hi, {user.full_name || user.email}
      </div>
      <button
        onClick={handleLogout}
        className="border-2 border-black px-4 py-2 font-bold uppercase"
      >
        Logout
      </button>
    </div>
  );
}