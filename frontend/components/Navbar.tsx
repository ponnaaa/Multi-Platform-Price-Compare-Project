import { NavbarAuth } from "@/components/NavbarAuth";
import Link from "next/link";
import { Bell, Heart, Search } from "lucide-react";

export function Navbar({ query = "" }: { query?: string }) {
  return (
    <header className="border-b-2 border-line bg-paper">
      <div className="mx-auto flex max-w-[1700px] items-center gap-4 px-6 py-4 lg:px-10">
        <Link href="/" className="flex items-center gap-3">
          <div className="flex h-12 w-12 items-center justify-center border-2 border-line bg-electric text-2xl font-black text-white">P</div>
          <div className="text-[clamp(1.8rem,2.4vw,2.8rem)] font-black uppercase leading-none tracking-[-0.07em]">
            Price/<span className="text-blaze">Compare</span>
          </div>
        </Link>

        <form action="/" className="ml-auto hidden flex-1 max-w-[850px] lg:flex">
          <div className="flex w-full border-2 border-line bg-white">
            <input
              name="q"
              defaultValue={query}
              placeholder="Search iPhone, sneakers, MacBook..."
              className="w-full bg-transparent px-6 py-4 text-2xl outline-none"
            />
            <button className="flex w-16 items-center justify-center bg-ink text-white">
              <Search className="h-7 w-7" />
            </button>
          </div>
        </form>

        <nav className="hidden items-center gap-7 text-xl font-medium uppercase lg:flex">
          <Link href="/#deals">Categories</Link>
          <Bell className="h-7 w-7" />
          <Link href="/favorites" aria-label="Favorites">
            <Heart className="h-7 w-7 cursor-pointer" />
          </Link>
          <NavbarAuth />
        </nav>
      </div>
    </header>
  );
}
