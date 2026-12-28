let price = 1000;
console.log("=== CHART SYRS / SYP ===");
console.log("S3r al-bidaya: " + price + " SYP");

for (let i = 0; i < 15; i++) {
  let change = Math.floor(Math.random() * 121) - 60;
  price = price + change;
  let bars = "";
  let count = Math.floor((price - 800) / 10);
  for (let j = 0; j < count; j++) bars += "|";
  let arrow = change >= 0 ? "▲" : "▼";
  console.log(price + " SYP " + arrow + " " + bars);
}
console.log("S3r al-nihaya: " + price + " SYP");
