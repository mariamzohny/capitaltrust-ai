import {forwardBackend} from "@/lib/backend";
import { authorized, unauthorized } from "@/lib/access";
export async function GET(req:Request) {
  if (!authorized(req)) return unauthorized();
  const id = new URL(req.url).searchParams.get("thread_id") || "";
  if(!/^[a-zA-Z0-9_-]{6,64}$/.test(id)) return Response.json({error:"Invalid thread ID"},{status:400});
  return forwardBackend(`/workflow/${encodeURIComponent(id)}`);
}
