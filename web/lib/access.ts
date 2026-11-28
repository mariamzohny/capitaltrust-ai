import { timingSafeEqual } from "node:crypto";
function same(a: string,b: string) {
  const x=Buffer.from(a); const y=Buffer.from(b);
  return x.length>0 && x.length===y.length && timingSafeEqual(x,y);
}
export function authorized(req: Request) {
  const expected=process.env.STUDIO_ACCESS_CODE || "";
  const supplied=req.headers.get("X-Studio-Access-Code") || "";
  return expected.length>=12 && same(expected,supplied);
}
export function unauthorized() { return Response.json({error:"Access denied. Enter the private studio access code configured by the website owner."},{status:401}); }
