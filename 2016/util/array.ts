export const permutations = <T>(orig: T[]): T[][] => {
  const output: T[][] = [];

  const swapInPlace = (
    curr: T[],
    a: number,
    b: number,
  ) => {
    const first = curr[a];
    const second = curr[b];

    if (first === undefined || second === undefined) {
      return;
    }

    curr[a] = second;
    curr[b] = first;
  };

  const generate = (n: number, arr: T[]) => {
    if (n === 1) {
      output.push([...arr]);
      return;
    }

    generate(n - 1, arr);

    for (let i = 0; i < n - 1; i++) {
      if (n % 2 === 0) {
        swapInPlace(arr, i, n - 1);
      } else {
        swapInPlace(arr, 0, n - 1);
      }

      generate(n - 1, arr);
    }
  };

  generate(orig.length, [...orig]);

  return output;
};

export const zip = <T>(...arrays: T[][]) => {
  const maxLength = Math.max(...arrays.map(x => x.length));
  return Array.from({ length: maxLength }, (_, i) =>
    arrays.map(array => array[i]).filter((value): value is T => value !== undefined),
  );
};

export const chunk = <T>(arr: T[], size = 1) =>
  Array.from(
    { length: Math.ceil(arr.length / size) },
    (_, i) => arr.slice(i * size, i * size + size),
  );

export const rotate = <T>(arr: T[][]) => {
  const firstRow = arr[0] ?? [];
  return firstRow.map((_, idx) => arr.map(row => row[idx]).reverse());
};

export const transpose = <T>(matrix: T[][]) => {
  const firstRow = matrix[0] ?? [];
  return firstRow.map((_, column) => matrix.map(row => row[column]));
};

function* windowGenerator<T>(arr: T[], size: number) {
  for (let i = 0; i + size <= arr.length; i++) {
    yield arr.slice(i, i + size);
  }
}

export const slidingWindow = <T>(arr: T[], size: number): T[][] => {
  return [...windowGenerator(arr, size)];
};
