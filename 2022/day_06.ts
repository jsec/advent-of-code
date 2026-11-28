import { getInput } from '#lib/input';

const findMarker = (buffer: string, markerSize: number) => {
  for (let i = 0; i + markerSize <= buffer.length; i++) {
    const marker = buffer.slice(i, i + markerSize);

    if (new Set(marker).size === marker.length) {
      return i + markerSize;
    }
  }
};

const input = getInput();
const p1 = findMarker(input, 4);
const p2 = findMarker(input, 14);

console.log('P1:', p1);
console.log('P2:', p2);
