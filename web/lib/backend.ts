export const backendUrl = process.env.BACKEND_URL?.trim().replace(/\/$/, "");
export const backendToken = process.env.BACKEND_API_TOKEN?.trim();
export async function forwardBackend(path: string, init?: RequestInit) {
  if (!backendUrl || !backendToken) return Response.json({ error: "The live AI backend has not been connected yet. This public site displays historical sample data." }, {status:503});
  try {
    const upstream = await fetch(`${backendUrl}${path}`, {
      ...init,
      headers: {"Content-Type":"application/json", "X-API-Token":backendToken, ...(init?.headers||{}) },
      cache: "no-store", signal: AbortSignal.timeout(180000),
    });
    const contentType=upstream.headers.get("content-type") || "application/json";
    const body=await upstream.text();
    return new Response(body,{status:upstream.status,headers:{"Content-Type":contentType,"Cache-Control":"no-store"}});
  } catch {
    return Response.json({error:"The Python AI service is unreachable or timed out. Check your backend deployment."},{status:502});
  }
}
