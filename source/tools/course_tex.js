// node tools/course_tex.js [file]  ->  ../book/course.tex (or the given file): course, author, school and emails for the book, from lib/course.json
const path = require('path');
const C = require('../lib/course.json');
const { esc, url, write } = require('./tex.js');
const mail = (a) => `\\href{mailto:${url(a)}}{${esc(a)}}`;
const name = C.author.split(',')[0].trim(), // without "Assoc. Prof."
  words = name.split(/\s+/),
  family = words.pop();
const macros = {
  bookcourse: esc(C.course),
  bookauthor: esc(C.author).replace(/\. (?=\p{L})/gu, '.~'),
  bookauthorname: esc(name),
  bookauthorcite: words.map((w) => esc(w[0]) + '.~').join('') + esc(family), // as in the lists of sources
  bookschool: esc(C.school),
  bookthanks: esc(C.thanks),
  bookdoi: `\\href{https://doi.org/${url(C.doi)}}{doi.org/${esc(C.doi)}}`,
  bookemails: C.emails.map(mail).join('\\bookemailsep '),
  bookfooteremail: mail(C.footerEmail),
};
write(
  process.argv[2] || path.join(__dirname, '../../book/course.tex'),
  '% Made by source/tools/course_tex.js from source/lib/course.json. Do not edit by hand.\n' +
    Object.entries(macros)
      .map(([k, v]) => `\\def\\${k}{${v}}\n`)
      .join(''),
);
console.log('author, school and emails');
