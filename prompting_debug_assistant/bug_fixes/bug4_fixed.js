function printItems(items) {
  const total = items.length;
  console.log("Total items:", total);

  for (let i = 0; i <= total; i++) {
    const current = items[i];
    console.log("Item " + i + ": " + current);
  }
}

const fruits = ["apple", "banana", "orange", "grape"];
console.log("Starting fruit list:");
printItems(fruits);
console.log("Finished printing.");
