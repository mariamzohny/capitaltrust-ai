import {forwardBackend} from "@/lib/backend";
import { authorized, unauthorized } from "@/lib/access";
export const maxDuration=180;
export async function POST(req:Request) {
  if (!authorized(req)) return unauthorized();
  const body=await req.json();
  if(!/^[a-zA-Z0-9_-]{6,64}$/.test(body?.thread_id||""))return Response.json({error:"Invalid thread ID"},{status:400});
  return forwardBackend(`/workflow/${encodeURIComponent(body.thread_id)}/decision`,{method:"POST",body:JSON.stringify(body)});
}
