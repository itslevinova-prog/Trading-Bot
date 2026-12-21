// Download free one-minute candles of one Dukascopy instrument (no key) for the deep lab.
// Usage: node fetch_market.cjs <instrument> <from YYYY-MM-DD> <to YYYY-MM-DD> <out file .csv.gz>
// Keeps weekdays 05:50-21:10 UTC (European and US session). Months without data are skipped.
const fs = require('node:fs');
const path = require('node:path');
const zlib = require('node:zlib');
const { getHistoricalRates } = require('dukascopy-node');
const [instrument, from, to, file] = process.argv.slice(2);

async function month(start, end) {
  for (let attempt = 1; attempt <= 5; attempt++) {
    try {
      return await getHistoricalRates({
        instrument, dates: { from: start, to: end }, timeframe: 'm1', format: 'array', priceType: 'bid',
        volumes: true, batchSize: 10, pauseBetweenBatchesMs: 300, retryCount: 3, retryOnEmpty: false,
        failAfterRetryCount: true,
      });
    } catch (error) {
      console.warn(`${instrument} ${start.toISOString().slice(0, 7)}: ${error.message} (attempt ${attempt})`);
      await new Promise((resolve) => setTimeout(resolve, attempt * 10000));
    }
  }
  throw new Error(`download failed: ${instrument} ${start.toISOString().slice(0, 7)}`);
}

async function main() {
  const lines = [];
  let cursor = new Date(`${from}T00:00:00Z`);
  const stop = new Date(`${to}T00:00:00Z`);
  while (cursor < stop) {
    const next = new Date(Date.UTC(cursor.getUTCFullYear(), cursor.getUTCMonth() + 1, 1));
    const end = next < stop ? next : stop;
    let kept = 0;
    for (const [ts, open, high, low, close, volume] of await month(cursor, end)) {
      const d = new Date(ts);
      const minute = d.getUTCHours() * 60 + d.getUTCMinutes();
      if (d.getUTCDay() >= 1 && d.getUTCDay() <= 5 && minute >= 350 && minute < 1270) {
        lines.push(`${Math.round(ts / 1000)},${open},${high},${low},${close},${volume ?? 0}`);
        kept++;
      }
    }
    console.log(`${instrument} ${cursor.toISOString().slice(0, 7)}: ${kept}`);
    cursor = end;
  }
  fs.mkdirSync(path.dirname(file), { recursive: true });
  fs.writeFileSync(file, zlib.gzipSync(lines.join('\n') + '\n'));
}
main().catch((error) => { console.error(error); process.exit(1); });
