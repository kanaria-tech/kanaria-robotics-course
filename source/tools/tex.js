// Small helpers for the scripts that write LaTeX (refs_tex.js, course_tex.js)
const fs = require('fs');
const esc = (s) => String(s).replace(/[\\{}$&#^_%~]/g, (c) => ({ '\\': '\\textbackslash{}', '^': '\\textasciicircum{}', '~': '\\textasciitilde{}' })[c] || '\\' + c);
// an address inside \href{...}
const url = (s) => s.replace(/[%#&_{}\\]/g, (c) => '\\' + c);
// first a new file, then the new name: nobody ever reads a half-written file. Unchanged content is not written again
const write = (file, text) => {
  if (fs.existsSync(file) && fs.readFileSync(file, 'utf8') === text) return;
  fs.writeFileSync(`${file}.${process.pid}`, text);
  fs.renameSync(`${file}.${process.pid}`, file);
};
module.exports = { esc, url, write };
