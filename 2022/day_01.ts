import { getSplitInput } from '#lib/input';
import { sum } from 'es-toolkit';

const elves = getSplitInput('\n\n')
  .map(group => group.trim().split('\n')
    .map(line => Number.parseInt(line.trim())))
  .map(elf => elf.reduce((acc, curr) => acc + curr, 0))
  .sort((a, b) => b - a);

console.log('P1:', Math.max(...elves));
console.log('P2:', sum(elves.slice(0, 3)));
