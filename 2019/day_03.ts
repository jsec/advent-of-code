import {
  hashPosition, manhattan, type Position, unhashPosition,
} from './util/grid/index.ts';
import { getInputLines } from './util/input.ts';

interface Step {
  direction: string;
  length: number;
}

const DIRECTIONS = new Map([
  ['D', { x: 1, y: 0 }],
  ['L', { x: 0, y: -1 }],
  ['R', { x: 0, y: 1 }],
  ['U', { x: -1, y: 0 }],
]);

const generatePath = (steps: Step[]): string[] => {
  const currentPos = { x: 0, y: 0 };
  const path: string[] = [];

  for (const step of steps) {
    const offset = DIRECTIONS.get(step.direction);

    if (!offset) {
      continue;
    }

    // eslint-disable-next-line @typescript-eslint/prefer-for-of
    for (let _ = 0; _ < step.length; _++) {
      currentPos.x += offset.x;
      currentPos.y += offset.y;
      path.push(hashPosition(currentPos));
    }
  }

  return path;
};

const findIntersections = (wires: string[][]): Position[] => {
  const sets = wires.map(w => new Set(w));

  return wires[0]!
    .filter(v => sets
      .slice(1)
      .every(w => w.has(v))).map(key => unhashPosition(key));
};

const p1 = (wires: string[][]): number => {
  const distances = findIntersections(wires).map(pos => manhattan(pos, { x: 0, y: 0 }));
  return Math.min(...distances);
};

const p2 = (wires: string[][]): number => {
  const sums = findIntersections(wires).map(p => wires.map(w => w.indexOf(hashPosition(p)) + 1)
    .reduce((a, c) => a + c, 0));

  return Math.min(...sums);
};

const wires = getInputLines()
  .map(line => line
    .split(',')
    .map((string_) => {
      return {
        direction: string_[0]!,
        length: Number.parseInt(string_.slice(1)),
      };
    }))
  .map(steps => generatePath(steps));

console.log('P1:', p1(wires));
console.log('P2:', p2(wires));
