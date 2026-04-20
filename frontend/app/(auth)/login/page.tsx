import { Navbar } from "@/components/Navbar";
import { AuthSplit } from "@/components/AuthSplit";

export default function LoginPage() {
  return (
    <main className="min-h-screen bg-paper">
      <Navbar />
      <AuthSplit mode="login" />
    </main>
  );
}
