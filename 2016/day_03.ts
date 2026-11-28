import { chunk, permutations, zip } from './util/array.ts';
import { getInputLines } from './util/input.ts';

const isValid = (arr: number[]): boolean => permutations(arr).every(a => a[0]! + a[1]! > a[2]!);

const input = getInputLines()
  .map(l => l
    .split(' ')
    .filter(x => x !== '')
    .map(n => Number.parseInt(n)));

const p1 = input
  .filter(triangle => isValid(triangle))
  .length;

const p2 = zip(...input)
  .map(i => chunk(i, 3)
    .filter(triangle => isValid(triangle))
    .length,
  ).reduce((a, c) => a + c, 0);

console.log('P1:', p1);
console.log('P2:', p2);
