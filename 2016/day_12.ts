import { getInputLines } from './util/input.ts';

const input = getInputLines();

const run = (cpu: Record<string, number>): number => {
  let currentIdx = 0;

  while (currentIdx < input.length) {
    const inst = input[currentIdx]!;
    const split = inst.split(' ');
    const cmd = split[0]!;

    if (split.length === 2) {
      const register = split[1]!;
      cpu[register] = (cpu[register] ?? 0) + (cmd === 'inc' ? 1 : -1);
      currentIdx += 1;
    } else {
      if (cmd === 'cpy') {
        const [, source = '', target = ''] = split;
        const value = Number.parseInt(source);
        cpu[target] = Number.isNaN(value) ? (cpu[source] ?? 0) : value;

        currentIdx += 1;
      } else {
        currentIdx += cpu[split[1]!] === 0 ? 1 : Number.parseInt(split[2]!);
      }
    }
  }

  return cpu['a'] ?? 0;
};

console.log('P1:', run({ a: 0, b: 0, c: 0, d: 0 }));
console.log('P2:', run({ a: 0, b: 0, c: 1, d: 0 }));
