const fs = require('fs');
let raseed = 0;
try { raseed = parseInt(fs.readFileSync('raseed.txt', 'utf8')) || 0; } catch(e) { raseed = 0; }

console.log("=== SHAM TADAWUL ===");
console.log("Amiltak: SYRS");
console.log("Raseedak: " + raseed + " SYRS");
console.log("Total Supply: 100,000,000 SYRS");
console.log("Al-Khazna: Markazi Sham Tadawul");
