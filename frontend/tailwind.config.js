/** @type {import('tailwindcss').Config} */
export default {
  content: ["./index.html", "./src/**/*.{js,jsx}"],
  theme: {
    extend: {
      fontFamily: {
        display: ['"Sora"', 'sans-serif'],
        body: ['"Inter"', 'sans-serif'],
      },
      colors: {
        graphite: {
          950: '#0B0E14',
          900: '#12161F',
          800: '#1B212C',
          700: '#252C39',
          600: '#3A4356',
        },
        dial: {
          amber: '#F5A524',
          blue: '#3B82F6',
          teal: '#22C1B8',
        },
      },
      boxShadow: {
        glow: '0 0 40px -10px rgba(59, 130, 246, 0.35)',
      },
    },
  },
  plugins: [],
}
