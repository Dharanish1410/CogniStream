export default {
  content: [
    "./index.html",
    "./src/**/*.{js,jsx}",
    "./node_modules/@tremor/**/*.{js,ts,jsx,tsx}",
  ],
  safelist: [
    { pattern: /^(bg|text|fill|stroke)-(blue|cyan|indigo|violet|amber|gray)-(50|100|200|300|400|500|600|700|800|900)$/ },
  ],
  theme: { extend: {} },
  plugins: [],
};