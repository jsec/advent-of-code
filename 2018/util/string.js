const areCharsUnique = (value) => {
  return new Set(value).size === value.length;
};

const diffByIndex = (string1, string2) => {
  const a = [...string1];
  const b = [...string2];

  return [...b.keys()].filter(pos => b[pos] !== a[pos]);
};

module.exports = {
  areCharsUnique,
  diffByIndex,
};
