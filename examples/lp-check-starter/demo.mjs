import assert from 'node:assert/strict';
import { createServer } from 'node:http';
import { once } from 'node:events';
import { readFile } from 'node:fs/promises';
import { check } from './check.mjs';

const html = await readFile(new URL('./fixture.html', import.meta.url));
const server = createServer((request, response) => {
  response.writeHead(200, {'Content-Type': 'text/html; charset=utf-8'});
  response.end(html);
});
server.listen(0, '127.0.0.1');
await once(server, 'listening');
try {
  const base = `http://127.0.0.1:${server.address().port}/`;
  const clean = await check(base);
  const stale = await check(base + '?stale=1');
  assert.deepEqual(clean, []);
  assert.deepEqual(stale, [390, 1280].map(width => ({
    width, case:'B', check:'transfer', expected:'裏庭の棚 B', actual:'北門の棚 A',
  })));
  console.log(JSON.stringify({clean, stale}, null, 2));
} finally {
  await new Promise((resolve, reject) => server.close(error => error ? reject(error) : resolve()));
}
