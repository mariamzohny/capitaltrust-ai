import {backendUrl} from "@/lib/backend";
export async function GET() { return Response.json({ website:"ok",backendConfigured: Boolean(backendUrl), data:"historical March 2024 EGX sample" }); }
