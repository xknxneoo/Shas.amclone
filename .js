const fs = require('fs');
let raseed = 0;
try { raseed = Number(fs.readFileSync('raseed.txt','utf8')) || 0; } catch(e) {}
raseed = raseed + 300;
fs.writeFileSync('raseed.txt', String(raseed));
console.log("raseedak al jadeed: " + raseed);
