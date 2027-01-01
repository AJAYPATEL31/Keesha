/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    './templates/**/*.html',
    './public/templates/**/*.html',
    './accounts/templates/**/*.html',
    './mortgages/templates/**/*.html',
    './consultations/templates/**/*.html',
    './documents/templates/**/*.html',
    './enquiries/templates/**/*.html',
    './dashboard/templates/**/*.html',
  ],
  theme: {
    extend: {
      colors: {
        navy: '#1B365D',
        gold: '#C5A059',
      },
    },
  },
  plugins: [],
}
