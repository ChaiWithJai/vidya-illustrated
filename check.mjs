import { DatabaseSync } from 'node:sqlite'
import { readdirSync, readFileSync, existsSync } from 'node:fs'
import { dirname, resolve } from 'node:path'
import assert from 'node:assert/strict'

const expected = [
  [['chunk',8,8],['faq',3,0],['slide',4,4]],
  [['A',2400],['B',800]],
  [[2,1]],
  [[3,2,1700]],
  [['Mon','ready'],['Tue','wait'],['Wed','ready']]
]
const files = readdirSync('chapters').filter(f => f.endsWith('.md')).sort()
assert.equal(files.length,expected.length)
for (const [i,file] of files.entries()) {
  const chapter = readFileSync('chapters/'+file,'utf8')
  const db = new DatabaseSync(':memory:')
  const sql = chapter.match(/```sql\n([\s\S]*?)\n```/)[1]
  const rows = db.prepare(sql).all().map(Object.values)
  assert.deepEqual(rows,expected[i])
  console.log(file, JSON.stringify(rows))
  db.close()
}
for (const f of ['README.md','SOURCES.md','ILLUSTRATING.md',...files.map(x=>'chapters/'+x)]) {
  for (const [,target] of readFileSync(f,'utf8').matchAll(/(?:\]\(|src=")([^")]+)/g)) {
    if (!target.startsWith('https://')) assert(existsSync(resolve(dirname(f),target)),target)
  }
}
