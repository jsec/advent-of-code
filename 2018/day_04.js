const dayjs = require('./util/datetime');
const { getInputLines } = require('./util/input');

const createRecord = (input) => {
  const [time, entry] = input.replace('[', '').split('] ');
  const entrySplit = entry.split(' ');

  const record = {
    entry,
    fellAsleep: false,
    id: 0,
    startedShift: false,
    timestamp: dayjs(time, 'YYYY-MM-DD HH:mm'),
    wokeUp: false,
  };

  switch (entrySplit[0]) {
    case 'falls': {
      record.fellAsleep = true;
      break;
    }
    case 'Guard': {
      record.startedShift = true;
      break;
    }
    case 'wakes': {
      record.wokeUp = true;
      break;
    }
    default: {
      break;
    }
  }
  return record;
};

const fillIds = (records) => {
  let onCall = 0;

  for (let record of records) {
    if (record.startedShift) {
      onCall = Number.parseInt(record.entry.split(' ')[1].slice(1));
    }

    record.id = onCall;
  }

  return records;
};

const analyze = (records) => {
  const map = {};
  let activeId = 0;
  let sleepTimestamp = 0;

  for (const record of records) {
    if (record.startedShift) {
      activeId = record.id;
      if (!map[activeId]) {
        map[activeId] = [];
      }
    }

    if (record.fellAsleep) {
      sleepTimestamp = record.timestamp;
    }

    if (record.wokeUp) {
      for (let i = sleepTimestamp.minute(); i < record.timestamp.minute(); i++) {
        map[activeId].push(i);
      }
    }
  }

  return map;
};

const getCounts = (arr) => {
  const counts = {};
  for (const minute of arr) {
    if (counts[minute]) {
      counts[minute] += 1;
    } else {
      counts[minute] = 1;
    }
  }

  return counts;
};

const p1 = (map) => {
  const ids = Object.keys(map);

  let laziestId = ids[0];
  for (const id of ids) {
    if (map[id].length >= map[laziestId].length) {
      laziestId = id;
    }
  }

  const counts = getCounts(map[laziestId]);

  let idealMinute = Object.keys(counts)[0];
  for (const key of Object.keys(counts)) {
    if (counts[key] > counts[idealMinute]) {
      idealMinute = key;
    }
  }

  return laziestId * idealMinute;
};

const p2 = (map) => {
  const maxById = {};

  for (const id of Object.keys(map)) {
    const counts = getCounts(map[id]);

    let best = { key: '', size: 0 };
    for (const minute of Object.keys(counts)) {
      if (counts[minute] > best.size) {
        best = { key: minute, size: counts[minute] };
      }
    }

    maxById[id] = best;
  }

  let optimum = {
    id: Object.keys(maxById)[0],
    minute: 0,
  };

  for (const id of Object.keys(maxById)) {
    const current = maxById[id];
    if (current.size > maxById[optimum.id].size) {
      optimum = {
        id,
        minute: current.key,
      };
    }
  }

  return Number.parseInt(optimum.id) * Number.parseInt(optimum.minute);
};

const records = fillIds(
  getInputLines()
    .map(line => createRecord(line))
    .sort((a, b) => a.timestamp.isAfter(b.timestamp) ? 1 : -1),
);

const map = analyze(records);

console.log('P1:', p1(map));
console.log('P2:', p2(map));
