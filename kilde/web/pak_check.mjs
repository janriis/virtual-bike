// Run by build_web.py: unpacks the packed data and stops the build unless it equals the original exactly.
import { readFileSync } from 'node:fs';
import { deepStrictEqual } from 'node:assert';
import { unpak } from './unpak.js';
const [packed, original] = process.argv.slice(2).map(f => JSON.parse(readFileSync(f, 'utf8')));
const t = performance.now(), D = unpak(packed); console.log('unpacked in', Math.round(performance.now() - t), 'ms');
const same = (a, b, at) => { try { deepStrictEqual(a, b); } catch { console.error('pak.py and unpak.js do not agree at', at); process.exit(1); } };
same(Object.keys(D).sort(), Object.keys(original).sort(), 'the top level');
for (const k in original) if (k !== 'town') same(D[k], original[k], k);
for (const k in original.town) if (k !== 'hand') same(D.town[k], original.town[k], 'town.' + k);
same(D.town.hand.length, original.town.hand.length, 'the number of houses'); original.town.hand.forEach((h, i) => same(D.town.hand[i], h, `house ${i} near ${h.o}`));
