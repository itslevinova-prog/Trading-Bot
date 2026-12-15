// Download free one-minute index data from Dukascopy (no key) for long backtests.
// USATECH.IDX (Nasdaq 100) stands in for NQ, USA500.IDX (S&P 500) for ES.
// Only weekday candles inside a UTC window are kept (default 05:50–12:10 = London morning).
// Usage: node fetch_history.cjs <from YYYY-MM-DD> <to YYYY-MM-DD> <out dir> [first HH:MM UTC] [last HH:MM UTC]
// Requires the npm package dukascopy-node (installed by the workflow, not part of the pnpm workspace).

const fs = require('node:fs');
const path = require('node:path');
const zlib = require('node:zlib');
const { getHistoricalRates } = require('dukascopy-node');

const INSTRUMENTS = { nq: 'usatechidxusd', es: 'usa500idxusd' };
const [from, to, outDir, first = '05:50', last = '12:10'] = process.argv.slice(2);
const toMinutes = (text) => Number(text.slice(0, 2)) * 60 + Number(text.slice(3, 5));
const FIRST = toMinutes(first);
const LAST = toMinutes(last);
if (!from || !to || !outDir) {
  console.error('usage: node fetch_history.cjs <from> <to> <out dir>');
  process.exit(2);
}

function keep(ts) {
  const d = new Date(ts);
  const day = d.getUTCDay();
  const minute = d.getUTCHours() * 60 + d.getUTCMinutes();
  return day >= 1 && day <= 5 && minute >= FIRST && minute < LAST;
}

async function month(instrument, start, end) {
  for (let attempt = 1; attempt <= 4; attempt++) {
    try {
      return await getHistoricalRates({
        instrument, dates: { from: start, to: end }, timeframe: 'm1', format: 'array', priceType: 'bid',
        volumes: true, batchSize: 10, pauseBetweenBatchesMs: 300, retryCount: 3, retryOnEmpty: true,
        failAfterRetryCount: false,
      });
    } catch (error) {
      console.warn(`${instrument} ${start.toISOString().slice(0, 10)}: ${error.message} (attempt ${attempt})`);
      await new Promise((resolve) => setTimeout(resolve, attempt * 5000));
    }
  }
  throw new Error(`download failed for ${instrument} ${start.toISOString().slice(0, 10)}`);
}

async function main() {
  fs.mkdirSync(outDir, { recursive: true });
  for (const [key, instrument] of Object.entries(INSTRUMENTS)) {
    const lines = [];
    let cursor = new Date(`${from}T00:00:00Z`);
    const stop = new Date(`${to}T00:00:00Z`);
    while (cursor < stop) {
      const next = new Date(Date.UTC(cursor.getUTCFullYear(), cursor.getUTCMonth() + 1, 1));
      const end = next < stop ? next : stop;
      const rows = await month(instrument, cursor, end);
      let kept = 0;
      for (const [ts, open, high, low, close, volume] of rows) {
        if (keep(ts)) {
          lines.push(`${Math.round(ts / 1000)},${open},${high},${low},${close},${volume ?? 0}`);
          kept++;
        }
      }
      console.log(`${key} ${cursor.toISOString().slice(0, 7)}: ${kept} candles`);
      cursor = end;
    }
    const file = path.join(outDir, `${key}.csv.gz`);
    fs.writeFileSync(file, zlib.gzipSync(lines.join('\n') + '\n'));
    console.log(`${file}: ${lines.length} candles`);
  }
}

main().catch((error) => {
  console.error(error);
  process.exit(1);
});
