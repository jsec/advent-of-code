const { countBy } = require('es-toolkit');

const areCharsUnique = (value) => {
  return new Set(value).size === value.length;
};

const charCount = (value) => {
  return countBy([...value], char => char);
};

module.exports = {
  areCharsUnique,
  charCount,
};
