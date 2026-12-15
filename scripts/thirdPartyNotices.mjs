import { readFileSync, readdirSync } from 'node:fs';
import { join } from 'node:path';

export const noticesFile = 'third-party-notices.txt';

function read(path) {
  const text = readFileSync(path, 'utf8');
  if (!text.trim()) throw Error('Empty notice source ' + path);
  return text;
}

// Include all declared browser dependencies, even those reached through workers,
// dynamic imports and CSS. Build helpers can also contribute runtime code.
export function notices(root) {
  const app = JSON.parse(read(join(root, 'package.json')));
  const packages = [...Object.keys(app.dependencies), 'vite', 'tailwindcss'].sort();
  const parts = [app.name + ' ' + app.version + '  /  Software notices', read(join(root, 'LICENSE'))];
  for (const name of packages) {
    const dir = join(root, 'node_modules', name);
    const pkg = JSON.parse(read(join(dir, 'package.json')));
    if (pkg.name !== name || !pkg.version) throw Error('Check package identity for ' + name);
    const files = readdirSync(dir)
      .filter((f) => /^(?:licen[cs]e|notice|copying|third[-_ ]party)(?:[. -]|$)/i.test(f))
      .sort();
    parts.push('='.repeat(70) + '\n' + name + ' ' + pkg.version);
    if (!files.some((f) => /^(?:licen[cs]e|copying)/i.test(f)))
      throw Error('Review missing license for ' + name);
    for (const file of files) parts.push(read(join(dir, file)));
    if (name === 'three') {
      // Three embeds Earcut in its core bundle, outside the npm dependency graph.
      // Source of the unmodified notice https://github.com/mapbox/earcut/blob/v3.0.2/LICENSE
      const src = read(join(dir, 'src/extras/lib/earcut.js'));
      if (!/copy of mapbox\/earcut version 3\.0\.2\r?$/m.test(src))
        throw Error('Check the Earcut version and upstream license bundled by Three.js.');
      parts.push(
        'Mapbox Earcut 3.0.2  /  embedded in three',
        read(join(root, 'scripts/notices/earcut-3.0.2-LICENSE.txt')),
      );
    }
  }

  return parts.join('\n\n') + '\n';
}
