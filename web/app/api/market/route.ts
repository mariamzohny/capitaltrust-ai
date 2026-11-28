import { dates, historyFor, summaryAt, tickers } from "@/lib/market";
export const dynamic = "force-static";
export async function GET() {
  return Response.json({ ...summaryAt(dates[dates.length-1]), dates, tickers, history: Object.fromEntries(tickers.map(t=>[t,historyFor(t)])), mockRate:47.85, isHistorical:true, isMockRate:true });
}
