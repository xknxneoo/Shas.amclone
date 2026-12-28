const fs = require('fs');
let raseed = parseInt(fs.readFileSync('raseed.txt', 'utf8')) || 0;
let amount = parseFloat(process.argv[2]);
let currency = process.argv[3];

let rates = {
  SYP: 0.001,
  USD: 10,
  EUR: 11,
  GOLD: 250,
  USDT: 10,
  BTC: 900000
};

if (!rates[currency]) {
  console.log("Hal 3imle msh mawjoude");
  process.exit();
}

let syrs = amount * rates[currency];
let newRaseed = raseed + syrs;
fs.writeFileSync('raseed.txt', String(newRaseed));

console.log("Ishtareit: " + syrs + " SYRS");
console.log("Bi: " + amount + " " + currency);
console.log("Raseedak al-jadid: " + newRaseed + " SYRS");
