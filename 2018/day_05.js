const { getInput } = require('./util/input');

const p2 = (polymer) => {
  const pairs = [...'abcdefghijklmnopqrstuvwxyz']
    .map(a => react(polymer.replaceAll(a, '').replaceAll(a.toUpperCase(), '')).length);

  return Math.min(...pairs);
};

const react = (polymer) => {
  let i = 0;
  while (polymer[i + 1]) {
    let curr = polymer.codePointAt(i);
    let next = polymer.codePointAt(i + 1);

    // lowercase/uppercase letters are always separated by 32
    // in the ASCII table
    if (Math.abs(curr - next) === 32) {
      polymer = polymer.slice(0, Math.max(0, i)) + polymer.slice(i + 2);
      i--;
    } else {
      i++;
    }
  }

  return polymer;
};

const input = getInput();
const polymer = react(input);

console.log('P1:', polymer.length);
console.log('P2:', p2(input));
