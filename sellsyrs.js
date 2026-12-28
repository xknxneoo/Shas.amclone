const fs = require('fs');
let raseed = parseInt(fs.readFileSync('raseed.txt', 'utf8')) || 0;
let amountSyrs = parseFloat(process.argv[2]);
let currency = process.argv[3];

let rates = {
  SYP: 1000,
  USD: 0.1,
  EUR: 0.09,
  GOLD: 0.004,
  USDT: 0.1
};

if (!rates[currency]) {
  console.log("Hal 3imle msh mawjoude");
  process.exit();
}
if (amountSyrs > raseed) {
  console.log("Raseedak ma bikafi!");
  process.exit();
}

let got = amountSyrs * rates[currency];
let newRaseed = raseed - amountSyrs;
fs.writeFileSync('raseed.txt', String(newRaseed));

console.log("Bi3t: " + amountSyrs + " SYRS");
console.log("Akhadt: " + got + " " + currency);
console.log("Raseedak al-jadid: " + newRaseed + " SYRS");
