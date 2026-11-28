const chunk = (arr, size = 1) =>
  Array.from(
    { length: Math.ceil(arr.length / size) },
    (_, i) => arr.slice(i * size, i * size + size),
  );

const createGrid = (rows, cols, fillChar = '-') =>
  Array.from({ length: rows }, () => Array.from({ length: cols }, () => fillChar));

const sortArray = (arr, asc = true) => {
  if (asc) {
    return arr.sort((a, b) => a - b);
  }

  return arr.sort((a, b) => b - a);
};

const zip = (arrays) => {
  return Array.from({
    length: Math.max(...arrays.map(a => a.length)),
  }, (_, i) => arrays.map(a => a[i]));
};

const rotate = (matrix) => {
  return matrix[0].map((_, idx) => matrix.map(row => row[idx]).reverse());
};

const itemCount = (arr, value) => arr.filter(x => x === value).length;

const flatten = (acc = [], item) => {
  if (Array.isArray(item)) {
    for (const child of item) {
      flatten(acc, child);
    }

    return acc;
  }
  acc.push(item);
  return acc;
};

const dedupe = (arr) => {
  return Array.from(new Set(arr.map(item => JSON.stringify(item))), item => JSON.parse(item));
};

const median = (arr) => {
  arr.sort((a, b) => a - b);
  const idx = Math.floor(arr.length / 2);

  return arr.length % 2 === 0 ? (arr[idx - 1] + arr[idx]) / 2 : arr[idx];
};

module.exports = {
  chunk,
  createGrid,
  dedupe,
  flatten,
  itemCount,
  median,
  rotate,
  sortArray,
  zip,
};
