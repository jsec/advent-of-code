import { getInputLines } from './util/input.ts';

const p1Keypad = [[1, 2, 3], [4, 5, 6], [7, 8, 9]];
const p2Keypad = [
  ['', '', '1', '', ''],
  ['', '2', '3', '4', ''],
  ['5', '6', '7', '8', '9'],
  ['', 'A', 'B', 'C', ''],
  ['', '', 'D', '', ''],
];

type Position = [number, number];

const moveMap = new Map<string, Position>([
  ['D', [1, 0]],
  ['L', [0, -1]],
  ['R', [0, 1]],
  ['U', [-1, 0]],
]);

let keys: (number | string)[] = [];

const move = (moves: string, current: Position, p2 = false): Position => {
  const keypad = p2 ? p2Keypad : p1Keypad;
  for (const move of moves) {
    const offset = moveMap.get(move);

    if (!offset) {
      continue;
    }

    const pos: Position = [current[0] + offset[0], current[1] + offset[1]];
    const max = p2 ? 4 : 2;
    if (pos[0] < 0 || pos[1] < 0 || pos[0] > max || pos[1] > max) {
      continue;
    }

    if (p2 && keypad[pos[0]]?.[pos[1]] === '') {
      continue;
    }

    current = pos;
  }

  const key = keypad[current[0]]?.[current[1]];

  if (key !== undefined) {
    keys.push(key);
  }

  return current;
};

const input = getInputLines();
let current: Position = [1, 1];
for (const moves of input) {
  current = move(moves, current);
}

console.log('P1:', keys.join(''));

keys = [];
current = [2, 0];
for (const moves of input) {
  current = move(moves, current, true);
}

console.log('P2:', keys.join(''));
