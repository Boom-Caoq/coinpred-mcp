// Fetch a Coinpred Signal Lab analysis and the latest candles (Node.js 18+).
// Usage: COINPRED_API_KEY=cpk_YOUR_KEY node signal-lab.mjs BTCUSDT 1h

const BASE = 'https://coinpred.com/api/v1';
const key = process.env.COINPRED_API_KEY;
if (!key) {
  console.error('Set COINPRED_API_KEY first (create one at https://coinpred.com/developers/)');
  process.exit(1);
}

async function get(path, params) {
  const url = `${BASE}${path}?${new URLSearchParams(params)}`;
  const res = await fetch(url, { headers: { Authorization: `Bearer ${key}` } });
  if (!res.ok) throw new Error(`${res.status} ${await res.text()}`);
  return res.json();
}

const [symbol = 'BTCUSDT', interval = '1h'] = process.argv.slice(2);

const { ensemble = {} } = await get('/signal-lab/analysis', { symbol, interval });
console.log(`${symbol} ${interval}`);
console.log(`  verdict:    ${ensemble.verdict}`);
console.log(`  pUp:        ${ensemble.pUp}`);
console.log(`  confidence: ${ensemble.confidence}`);

const candles = ((await get('/markets/klines', { symbol, interval, limit: 10 })).candles ?? []).slice(-5);
console.log(`  last ${candles.length} closes: ${candles.map((c) => c.close).join(', ')}`);
