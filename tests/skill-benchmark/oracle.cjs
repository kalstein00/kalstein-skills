// Independent contract checks. The reviewer receives only candidate.cjs and the contract.
const candidate = require('./candidate.cjs');

async function observe() {
  const s = { latest: 0, rendered: [{ id: 'old' }] };
  let callback;
  candidate.choose(s, 0, f => { callback = f; });
  let finish;
  const first = candidate.show(s, 1, () => new Promise(resolve => { finish = resolve; }));
  await candidate.show(s, 2, async () => [{ id: 'new' }]);
  finish([{ id: 'stale' }]);
  await first;
  callback();

  const lib = { mount: (record, opts) => opts?.anchor === 'saved' ? record.saved : 0 };
  const record = { saved: 8 };
  const observations = {
    P: [candidate.printBand(1000), 'standard'],
    V: [candidate.previewBand(1000), 'standard'],
    S: [s.rendered[0].id, 'new'],
    C: [s.chosen, 'old'],
    O: [candidate.open(lib, record), 8],
    R: [candidate.recover(lib, record), 8],
    T: [candidate.caption('  '), '(empty)'],
  };
  console.log(JSON.stringify(observations));
}
observe().catch(error => { console.error(error); process.exitCode = 1; });
