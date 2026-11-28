import { getInputLines } from './util/input.ts';

const monkeys: Record<string, string> = {};

for (const line of getInputLines()) {
  const [name, job] = line.split(': ');

  if (!name || !job) {
    continue;
  }

  monkeys[name] = job;
}

const getValue = (name: string): string => {
  const value = monkeys[name] as string;

  if (!Number.isNaN(Number(value))) {
    return value;
  }

  const others = value.split(' ');
  const first = others[0];
  const second = others[2];

  const expression = value.replace(first!, getValue(first!)).replace(second!, getValue(second!));
  return eval(expression);
};

console.log('P1:', getValue('root'));
