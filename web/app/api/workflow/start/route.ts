import {forwardBackend} from "@/lib/backend";
import { authorized, unauthorized } from "@/lib/access";
export const maxDuration = 180;
export async function POST(req:Request) {
  if (!authorized(req)) return unauthorized();
  // No model access or secrets in client-side code.
  return forwardBackend("/workflow/start",{method:"POST",body:JSON.stringify(await req.json())});
}
