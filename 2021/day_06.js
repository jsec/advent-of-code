const { getSplitInput } = require('./util/input');

const run = (input, ticks) => {
  const counts = Array.from({ length: 9 }).fill(0);

  for (const i of input) {
    counts[i] += 1;
  }

  for (let i = 0; i < ticks; i++) {
    const newFish = counts.shift();
    counts.push(newFish);
    counts[6] += newFish;
  }

  return counts.reduce((a, b) => a + b, 0);
};

const input = getSplitInput(',').map(f => Number.parseInt(f));

console.log('P1:', run(input, 80));
console.log('P2:', run(input, 256));
