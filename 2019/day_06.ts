import { getInputLines } from './util/input.ts';

const map: Record<string, string> = {};

for (const line of getInputLines()) {
  const [center, orbiter] = line.split(')');

  if (!center || !orbiter) {
    continue;
  }

  map[orbiter] = center;
}

let orbits = 0;
for (const value of Object.values(map)) {
  let count = 0;
  let iter = map[value];
  while (iter) {
    count++;
    iter = map[iter];
  }

  // Add one to account for COM
  orbits += count + 1;
}

console.log('P1:', orbits);
