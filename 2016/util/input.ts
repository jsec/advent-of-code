import { readFileSync } from 'node:fs';

export function getRawInput() {
  return readFileSync(process.env.AOC_INPUT!, 'utf8');
}

export function getInput() {
  return getRawInput().trim();
}

export function getSplitInput(delimiter = '\n') {
  return getInput().split(delimiter);
}

export function getInputLines() {
  return getSplitInput().map(l => l.trim());
}
