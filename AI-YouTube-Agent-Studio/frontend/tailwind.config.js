/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        border: "hsl(var(--border))",
        input: "hsl(var(--input))",
        ring: "hsl(var(--ring))",
        background: "#020617",
        foreground: "#f8fafc",
        neonBlue: "#00f3ff",
        neonPurple: "#bc13fe",
        neonGreen: "#39ff14",
        darkPanel: "#0f172a",
      },
      boxShadow: {
        'neon-blue': '0 0 5px #00f3ff, 0 0 20px #00f3ff',
        'neon-purple': '0 0 5px #bc13fe, 0 0 20px #bc13fe',
        'neon-green': '0 0 5px #39ff14, 0 0 20px #39ff14',
      }
    },
  },
  plugins: [],
}
