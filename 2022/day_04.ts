import { sortArray } from './util/array.ts';
import { getInputLines } from './util/input.ts';

const getAssignments = (line: string): number[][] => {
  const assignments: number[][] = [];
  for (const ids of line.split(',')) {
    const [start, end] = ids.split('-').map(x => Number.parseInt(x));
    const sections = [start!, end!];
    for (let i = start! + 1; i < end!; i++) {
      sections.push(i);
    }

    assignments.push(sortArray(sections, true));
  }

  return assignments;
};

const findOverlap = (assignments: number[][], full = false) => {
  const [first, second] = assignments;
  if (full) {
    return first?.every(f => second?.includes(f)) || second?.every(s => first?.includes(s));
  }

  return first?.some(f => second?.includes(f)) || second?.some(s => first?.includes(s));
};

const pairs = getInputLines()
  .map(line => getAssignments(line));

const p1 = pairs
  .map(a => findOverlap(a, true))
  .filter(Boolean)
  .length;

console.log('P1:', p1);

const p2 = pairs
  .map(a => findOverlap(a))
  .filter(Boolean)
  .length;

console.log('P2:', p2);
