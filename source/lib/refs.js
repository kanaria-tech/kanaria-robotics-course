// The references of the course: lib/references.json, formatted in one way for slides and book.
const fs = require('fs'),
  path = require('path');
const FILE = path.join(__dirname, 'references.json');
// references.json plus references.d/*.json (new entries of one lecture, so that several people can work at the same time)
let db = null;
const DB = () => {
  if (db) return db;
  db = JSON.parse(fs.readFileSync(FILE, 'utf8'));
  const dir = path.join(__dirname, 'references.d');
  for (const f of fs.existsSync(dir) ? fs.readdirSync(dir).filter((f) => f.endsWith('.json')).sort() : [])
    for (const [k, v] of Object.entries(JSON.parse(fs.readFileSync(path.join(dir, f), 'utf8')))) {
      if (db[k] && (db[k].doi || db[k].arxiv || db[k].title) !== (v.doi || v.arxiv || v.title)) throw new Error(`two different references with the id ${k} (${f})`);
      db[k] = { ...v, ...db[k] };
    }
  return db;
};
const initials = (n) =>
  n
    .trim()
    .split(/\s+/)
    .map((w) => w.split('-').map((q) => q[0].toUpperCase() + '.').join('-'))
    .join(' ');
const person = (a) => {
  const [family, given] = a.split(/,\s*/);
  return given ? `${initials(given)} ${family}` : family;
};
const people = (r, most = 6) => {
  if (!r.authors || !r.authors.length) return r.org || '';
  const l = r.authors.map(person);
  if (l.length > most) return l[0] + ' et al.';
  return l.length < 3 ? l.join(' and ') : l.slice(0, -1).join(', ') + ' and ' + l[l.length - 1];
};
const get = (id) => {
  const r = DB()[id];
  if (!r) throw new Error('no reference ' + id + ' in lib/references.json');
  return r;
};
// A standard is known by its number: "ISO 10218-1 (2025)", not "ISO (2025)"
const standard = (r) =>
  r.type === 'standard' && /^(ISO|IEC|IEEE|SAE)\b/.test(r.number || '')
    ? r.number.replace(/ \(.*\)$/, '').replace(/:.*$/, '').replace(new RegExp(`[-_]${r.year || 'no year'}\\d*$`), '')
    : '';
// "Zhou et al. (2019)", for the source line of a slide or inside a sentence
const cite = (id) => {
  const r = get(id),
    f = (r.authors || []).map((a) => a.split(',')[0]);
  const who = !f.length ? standard(r) || r.short || r.org : f.length === 1 ? f[0] : f.length === 2 ? f.join(' and ') : f[0] + ' et al.';
  // EU laws carry the year in their number: Regulation (EU) 2016/679
  return r.year && !(!f.length && who.includes(`${r.year}/`)) ? `${who} (${r.year})` : who;
};
// Parts of a full entry: before the title, title, after the title, link
const parts = (id) => {
  const r = get(id),
    book = ['book', 'standard', 'report', 'thesis', 'manual'].includes(r.type);
  const tail = [];
  if (r.container) tail.push((r.type === 'paper-conference' || r.type === 'chapter' ? 'In ' : '') + '//' + r.container + '//');
  if (r.edition) tail.push(r.edition);
  if (r.volume) tail.push(r.volume + (r.issue ? `(${r.issue})` : ''));
  if (r.number) tail.push(r.number);
  if (r.pages) tail.push(r.pages);
  if (r.publisher) tail.push(r.publisher);
  if (r.year) tail.push(String(r.year));
  const link = r.doi ? 'https://doi.org/' + r.doi : r.arxiv ? 'https://arxiv.org/abs/' + r.arxiv : r.url || (r.isbn ? 'ISBN ' + r.isbn : '');
  return { who: people(r), title: r.title, italicTitle: book, tail: tail.join(', '), link, accessed: r.doi || r.arxiv || r.isbn ? '' : day(r.accessed) };
};
const show = (link) => link.replace(/^https?:\/\/(www\.)?/, '').replace(/^doi\.org\//, 'doi:').replace(/^arxiv\.org\/abs\//, 'arXiv:').replace(/\/$/, '');
// one entry in the mini markup of the slides
const MONTHS = 'January February March April May June July August September October November December'.split(' ');
// 2026-12-26 -> 26 December 2026. Other forms stay as they are
const day = (d) => String(d || '').replace(/^(\d{4})-(\d\d)-(\d\d)$/, (_, y, m, n) => `${+n} ${MONTHS[m - 1]} ${y}`);
const stop = (s) => (/[.?!]$/.test(s) ? s + ' ' : s + '. '); // no second full stop after a title that ends in one
const slide = (id, note) => {
  const p = parts(id);
  return [p.who && p.who + ': ', p.italicTitle ? `//${p.title}//${/[.?!]$/.test(p.title) ? ' ' : '. '}` : stop(p.title), p.tail && stop(p.tail), show(p.link), p.accessed ? ` (seen ${p.accessed})` : '', note ? `. ${note}` : '']
    .filter(Boolean)
    .join('');
};
module.exports = { DB, FILE, get, cite, parts, slide, show };
