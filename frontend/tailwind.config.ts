import type { Config } from "tailwindcss";

const config: Config = {
  content: [
    "./app/**/*.{js,ts,jsx,tsx,mdx}",
    "./components/**/*.{js,ts,jsx,tsx,mdx}",
    "./lib/**/*.{js,ts,jsx,tsx,mdx}"
  ],
  theme: {
    extend: {
      colors: {
        ink: "#050505",
        paper: "#efefee",
        electric: "#1140ff",
        blaze: "#ff4a0a",
        line: "#111111",
        muted: "#6d6d6d"
      },
      boxShadow: {
        block: "7px 7px 0 #000"
      },
      fontFamily: {
        sans: ["Arial", "Helvetica", "sans-serif"],
        mono: ["Courier New", "monospace"]
      }
    },
  },
  plugins: [],
};
export default config;
