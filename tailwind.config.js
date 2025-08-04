/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    './templates/**/*.html',
    './**/templates/**/*.html',
    './static/**/*.js',
  ],
  theme: {
    extend: {ffontFamily: {
        nsw: ['"Playwrite AU NSW"', 'serif'],
        qld: ['"Playwrite AU QLD"', 'serif'],
      },
      },
  },
  plugins: [],
}
