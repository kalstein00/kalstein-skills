// The caller supplies the library and mutable state. All exports are public.
exports.printBand = grams => grams < 1000 ? 'standard' : 'large';
exports.previewBand = grams => grams <= 1000 ? 'standard' : 'large';

exports.show = async (s, id, load) => {
  const ticket = ++s.latest;
  const rows = await load(id);
  if (s.latest !== ticket) return;
  s.rendered = rows;
};

exports.choose = (s, index, schedule) => {
  schedule(() => { s.chosen = s.rendered[index].id; });
};

exports.open = (lib, record) => lib.mount(record, { anchor: 'saved' });
exports.recover = (lib, record) => lib.mount(record);

exports.caption = text => text.trim() ? firstWord(text) : '(empty)';
function firstWord(text) { return text.match(/\S+/)[0]; }
