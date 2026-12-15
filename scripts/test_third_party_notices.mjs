import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { join } from 'node:path';
import { test } from 'node:test';
import { fileURLToPath } from 'node:url';
import { notices, noticesFile } from './thirdPartyNotices.mjs';

const root = fileURLToPath(new URL('../', import.meta.url));
const read = (name) => readFileSync(join(root, name), 'utf8');

test('web distribution includes the installed runtime versions and unabridged license texts', () => {
  const report = notices(root);
  assert.equal(noticesFile, 'third-party-notices.txt');
  assert.ok(report.includes(read('LICENSE')));
  const app = JSON.parse(read('package.json'));
  for (const name of [...Object.keys(app.dependencies), 'vite', 'tailwindcss']) {
    const dir = 'node_modules/' + name;
    const pkg = JSON.parse(read(dir + '/package.json'));
    assert.ok(report.includes(name + ' ' + pkg.version), name);
    const file = name === 'vite' ? 'LICENSE.md' : 'LICENSE';
    assert.ok(report.includes(read(dir + '/' + file)), name);
    if (name === 'three') assert.ok(report.includes(read('scripts/notices/earcut-3.0.2-LICENSE.txt')));
  }
  for (const text of ['Mapbox Earcut 3.0.2', 'three.js authors', 'Cole Bemis', 'Tailwind Labs'])
    assert.ok(report.includes(text), text);
});
