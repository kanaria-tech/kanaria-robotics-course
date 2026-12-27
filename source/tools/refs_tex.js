// node tools/refs_tex.js [file]  ->  ../book/refs.tex (or the given file): every reference as \defref{id}{short}{full entry}.
// In the book: \source{id} and \citeref{id}, see book/robobook.sty
const fs = require('fs'),
  path = require('path');
const R = require('../lib/refs.js');
const { esc, url, write } = require('./tex.js');
const it = (s) => esc(s).replace(/\/\/(.+?)\/\//g, '\\emph{$1}');
const names = (s) => esc(s).replace(/(\p{Lu}\.) (?=\p{L})/gu, '$1~'); // the initials stay with the family name
const breakable = (s) => esc(s).replace(/(\/|(?<!^doi:10)\.|\\_|=|\?|\\&)(?=.)/g, '$1\\allowbreak{}'); // a long address may be broken here
const entry = (id) => {
  const p = R.parts(id),
    end = /[.?!]$/.test(p.title) ? '' : '.';
  const link = p.link.startsWith('http') ? `\\href{${url(p.link)}}{\\reflink{${breakable(R.show(p.link))}}}` : `\\reflink{${esc(p.link)}}`;
  return [
    (p.who ? names(p.who) + ': ' : '') + (p.italicTitle ? `\\emph{${esc(p.title)}}` : esc(p.title)) + end,
    p.tail && it(p.tail.replace(/:(\d{4}), \1$/, ':$1')) + '.', // ISO 10218-1:2025, not "ISO 10218-1:2025, 2025"
    p.link && link,
    p.accessed && `(seen ${p.accessed})`,
  ]
    .filter(Boolean)
    .join(' ');
};
const short = (id) => esc(R.cite(id)).replace(' et al. (', ' et~al.~(').replace(/ \((\d{4})\)$/, '~($1)');
const ids = Object.keys(R.DB()).sort();
write(
  process.argv[2] || path.join(__dirname, '../../book/refs.tex'),
  '% Made by source/tools/refs_tex.js from source/lib/references.json and references.d/. Do not edit by hand.\n' +
    ids.map((id) => `\\defref{${id}}{${short(id)}}{${entry(id)}}\n`).join(''),
);
console.log(ids.length, 'references');

// the format of docs/HOWTO.md
const TYPES = ['article-journal', 'paper-conference', 'chapter', 'book', 'preprint', 'standard', 'report', 'thesis', 'manual', 'web', 'software', 'dataset', 'video'],
  CHECKED = ['crossref', 'datacite', 'arxiv', 'publisher', 'library', 'site', 'pending'];
for (const [id, r] of Object.entries(R.DB())) {
  if (!TYPES.includes(r.type)) console.log(`  ! ${id}: unknown type ${r.type}`);
  if (!CHECKED.includes(r.checked)) console.log(`  ! ${id}: unknown "checked": ${r.checked}`);
  if (!r.title || (!r.year && !r.accessed && !/\d{4}$/.test(r.number || ''))) console.log(`  ! ${id}: no title or no year`);
}
