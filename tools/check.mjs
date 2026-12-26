import { DatabaseSync } from 'node:sqlite'
import { readdirSync, readFileSync, existsSync } from 'node:fs'
import { dirname, resolve } from 'node:path'
import assert from 'node:assert/strict'

import { fileURLToPath } from 'node:url'

process.chdir(fileURLToPath(new URL('../', import.meta.url)))
const read = path => readFileSync(path, 'utf8')
const expected = JSON.parse(read('tools/expected.json'))
const trials = JSON.parse(read('tools/reader/picture_tests.json'))
const reader = read('reader.html')
assert.equal(trials.length, 18)
assert(reader.includes('id="practice"'))
const files = [...read('CONTENTS.md').matchAll(/^\d+\. \[([^\]]+)\]\((chapters\/.+?)\)$/gm)]
assert.equal(files.length, 18)
assert.deepEqual(
  [...read('README.md').matchAll(/^\d+\. \[([^\]]+)\]\((chapters\/.+?)\)$/gm)].map(m => m[0]),
  files.map(m => m[0]),
  'README and detailed contents must list the same chapters in order'
)
assert(!reader.includes('../README.md'), 'The offline reader must not depend on GitHub navigation')
const used = new Set()
assert.equal(expected.length, 18)
for (const [i,[, title, path]] of files.entries()) {
  const chapter = read(path)
  assert(chapter.includes('# '+(i+1)+'　'+title+'\n'),path)
  assert(read('CONTENTS.md').includes('['+title+']('+path+')'))
  assert(chapter.match(/!\[/g).length >= 3, path)
  const figures = [...chapter.matchAll(/!\[([^\]]+)\]\(\.\.\/(figures\/[^)]+)\)/g)]
  const {before, after, question, answer} = trials[i]
  assert(before >= 1 && before < after && after <= figures.length, path)
  assert(question && answer && reader.includes(question), path)
  for (const [,alt,svg] of figures) {
    used.add(svg)
    assert(alt && reader.includes(Buffer.from(read(svg)).toString('base64')), svg)
  }
  const db = new DatabaseSync(':memory:')
  const sql = chapter.match(/```sql\n([\s\S]*?)\n```/)[1]
  assert.deepEqual(db.prepare(sql).all().map(Object.values), expected[i], path)
  db.close()
  console.log(path, chapter.trim().split(/\s+/).length, 'words', chapter.match(/!\[/g).length, 'figures')
}
for (const file of readdirSync('figures').filter(f => f.endsWith('.svg'))) {
  assert(used.has('figures/' + file), 'Unused illustration: ' + file)
}
for (const folder of ['.', 'chapters', 'docs']) {
  for (const file of readdirSync(folder).filter(f=>f.endsWith('.md'))) {
    const f = resolve(folder,file)
    for (const [,target] of read(f).matchAll(/(?:\]\(|src=")([^")]+)/g)) {
      if (target.startsWith('https://')) continue
      const [path,fragment]=target.split('#')
      const dest=resolve(dirname(f),path)
      assert(existsSync(dest),target)
      if (fragment) {
        const anchors=[...read(dest).matchAll(/^#+ (.*)$/gm)].map(m=>m[1].toLowerCase().replace(/[^a-z0-9 ]/g,'').replaceAll(' ','-'))
        assert(anchors.includes(fragment)||read(dest).includes('id="'+fragment+'"'),target)
      }
    }
  }
}
console.log('SQL, titles, local links and anchors passed')
