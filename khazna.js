const fs = require('fs');
let raseed = parseInt(fs.readFileSync('raseed.txt', 'utf8')) || 0;
let total = 100000000;
let khazna = total - raseed;
console.log("=== KHAZNA MARKAZI ===");
console.log("Total Supply: " + total + " SYRS");
console.log("Raseedak: " + raseed + " SYRS");
console.log("Fil Khazna: " + khazna + " SYRS");
console.log("Al-Khazna: Sham Cash - Sham Tadawul");
