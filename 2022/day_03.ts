import { chunk } from './util/array.ts';
import { getInputLines } from './util/input.ts';

let alphabet = 'abcdefghijklmnopqrstuvwxyz';
alphabet += alphabet.toUpperCase();

const priorities: Record<string, number> = {};
for (const [x, element] of [...alphabet].entries()) {
  priorities[element] = x + 1;
}

const getScore = (lines: string[]) => {
  for (const char of alphabet) {
    if (lines.every(l => l.includes(char))) {
      return priorities[char] ?? 0;
    }
  }

  return 0;
};

const rucksacks = getInputLines();

const p1 = rucksacks
  .map((rucksack) => {
    const median = rucksack.length / 2;
    return [rucksack.slice(0, Math.max(0, median)), rucksack.slice(Math.max(0, median))];
  })
  .map(group => getScore(group))
  .reduce((acc, curr) => acc + curr, 0);

console.log('P1:', p1);

const p2 = chunk(rucksacks, 3)
  .map(group => getScore(group))
  .reduce((acc, curr) => acc + curr, 0);

console.log('P2:', p2);
