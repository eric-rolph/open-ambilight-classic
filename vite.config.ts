import { createHash } from 'node:crypto';
import { readFileSync, readdirSync, statSync, writeFileSync } from 'node:fs';
import { join, sep } from 'node:path';
import { defineConfig } from 'vite';
import { notices, noticesFile } from './scripts/thirdPartyNotices.mjs';
import tailwindcss from '@tailwindcss/vite';

export default defineConfig({
  base: './',
  plugins: [
    {
      name: 'local-software-notices',
      apply: 'serve',
      configureServer(server) {
        server.middlewares.use('/' + noticesFile, (_request, response) => {
          response.setHeader('Content-Type', 'text/plain; charset=utf-8');
          response.end(notices(server.config.root));
        });
      },
    },
    tailwindcss(),
    {
      name: 'classic-precache',
      apply: 'build',
      enforce: 'post',
      generateBundle() {
        this.emitFile({ type: 'asset', fileName: noticesFile, source: notices(process.cwd()) });
      },
      writeBundle({ dir }) {
        if (!dir) throw Error('Classic needs an output directory for its offline application.');
        // Enumerate the completed output so dynamic imports, audio workers, fonts,
        // and files copied from public/ are available even before their first use.
        const files = readdirSync(dir, { recursive: true })
          .filter((name) => name !== 'sw.js' && statSync(join(dir, name)).isFile())
          .map((name) => name.split(sep).join('/'))
          .sort();
        if (!files.includes('index.html')) throw Error('Classic build is missing index.html.');
        const path = join(dir, 'sw.js');
        const worker = readFileSync(path, 'utf8');
        const hash = createHash('sha256').update(worker);
        for (const name of files) hash.update(name).update(readFileSync(join(dir, name)));
        const release = { id: hash.digest('hex').slice(0, 20), files };
        // Embedding the list makes every release update the worker in one request.
        writeFileSync(path, 'self.classicBuild = ' + JSON.stringify(release) + ';\n' + worker);
      },
    },
  ],
  server: {
    host: '0.0.0.0', // Allow local network / Android phone access
    port: 3000,
  },
});
