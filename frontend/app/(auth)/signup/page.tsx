import { Navbar } from "@/components/Navbar";
import { AuthSplit } from "@/components/AuthSplit";

export default function SignupPage() {
  return (
    <main className="min-h-screen bg-paper">
      <Navbar />
      <AuthSplit mode="signup" />
    </main>
  );
}
