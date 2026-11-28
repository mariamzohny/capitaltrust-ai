export type MarketRow = { date: string; ticker: string; open: number; close: number; volume: number; sector: string; change: number };
export type MarketSummary = { date: string; companies: number; avgChange: number; totalVolume: number; best: MarketRow; worst: MarketRow; rows: MarketRow[]; trend: { date: string; value: number }[]; series: { date: string; close: number; ticker: string }[] };

// Values are parsed from the user's original March 2024 sample EGX CSV, not live market data.
const source: Array<[string,string,number,number,number,string]> = [
  [
    "2024-03-05",
    "COMI",
    75.2,
    74.5,
    1504500,
    "Financial Services, Banking"
  ],
  [
    "2024-03-05",
    "FWRY",
    5.1,
    5.15,
    3500200,
    "Information Technology, Fintech"
  ],
  [
    "2024-03-05",
    "EAST",
    28.4,
    28.0,
    845000,
    "Consumer Goods, Tobacco"
  ],
  [
    "2024-03-05",
    "TMGH",
    26.5,
    27.1,
    4200100,
    "Real Estate, Development"
  ],
  [
    "2024-03-05",
    "HRHO",
    17.3,
    17.0,
    1102000,
    "Financial Services, Investment"
  ],
  [
    "2024-03-05",
    "SWDY",
    32.1,
    31.8,
    950000,
    "Industrial Goods, Utilities"
  ],
  [
    "2024-03-05",
    "ABUK",
    82.5,
    81.0,
    560000,
    "Basic Resources, Chemicals"
  ],
  [
    "2024-03-05",
    "ORAS",
    155.0,
    154.0,
    120000,
    "Construction, Materials"
  ],
  [
    "2024-03-06",
    "COMI",
    74.5,
    83.0,
    5600000,
    "Financial Services, Banking"
  ],
  [
    "2024-03-06",
    "FWRY",
    5.15,
    5.6,
    8200500,
    "Information Technology, Fintech"
  ],
  [
    "2024-03-06",
    "EAST",
    28.0,
    31.5,
    2300000,
    "Consumer Goods, Tobacco"
  ],
  [
    "2024-03-06",
    "TMGH",
    27.1,
    29.8,
    6700000,
    "Real Estate, Development"
  ],
  [
    "2024-03-06",
    "HRHO",
    17.0,
    18.9,
    3400000,
    "Financial Services, Investment"
  ],
  [
    "2024-03-06",
    "SWDY",
    31.8,
    35.2,
    2100000,
    "Industrial Goods, Utilities"
  ],
  [
    "2024-03-06",
    "ABUK",
    81.0,
    88.5,
    1500000,
    "Basic Resources, Chemicals"
  ],
  [
    "2024-03-06",
    "ORAS",
    154.0,
    165.0,
    450000,
    "Construction, Materials"
  ],
  [
    "2024-03-07",
    "COMI",
    83.0,
    80.5,
    4100000,
    "Financial Services, Banking"
  ],
  [
    "2024-03-07",
    "FWRY",
    5.6,
    5.45,
    4500000,
    "Information Technology, Fintech"
  ],
  [
    "2024-03-07",
    "EAST",
    31.5,
    30.2,
    1800000,
    "Consumer Goods, Tobacco"
  ],
  [
    "2024-03-07",
    "TMGH",
    29.8,
    28.5,
    4100000,
    "Real Estate, Development"
  ],
  [
    "2024-03-07",
    "HRHO",
    18.9,
    18.2,
    2200000,
    "Financial Services, Investment"
  ],
  [
    "2024-03-07",
    "SWDY",
    35.2,
    34.1,
    1600000,
    "Industrial Goods, Utilities"
  ],
  [
    "2024-03-07",
    "ABUK",
    88.5,
    85.0,
    900000,
    "Basic Resources, Chemicals"
  ],
  [
    "2024-03-07",
    "ORAS",
    165.0,
    160.0,
    320000,
    "Construction, Materials"
  ]
];
export const marketRows: MarketRow[] = source.map(([date,ticker,open,close,volume,sector])=>({ date,ticker,open,close,volume,sector,change: +(100*(close-open)/open).toFixed(2) }));
export const dates = [...new Set(marketRows.map(x=>x.date))].sort();
export const tickers = [...new Set(marketRows.map(x=>x.ticker))].sort();
export function summaryAt(date: string): MarketSummary {
  const rows = marketRows.filter(x=>x.date===date).sort((a,b)=>b.change-a.change);
  const totalVolume = rows.reduce((n,r)=>n+r.volume,0);
  const avgChange = +(rows.reduce((n,r)=>n+r.change,0)/Math.max(rows.length,1)).toFixed(2);
  const trend = dates.map(d=>({ date:d.slice(5), value:+(marketRows.filter(r=>r.date===d).reduce((n,r)=>n+r.change,0)/8).toFixed(2) }));
  return { date, companies:rows.length,avgChange,totalVolume,best:rows[0],worst:rows[rows.length-1], rows,trend,series:[] };
}
export function historyFor(ticker:string) { return marketRows.filter(r=>r.ticker===ticker).map(r=>({date:r.date.slice(5),close:r.close,change:r.change})); }
