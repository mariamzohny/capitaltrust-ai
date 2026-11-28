import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "CapitalTrust AI — Financial Intelligence",
  description: "An agentic financial intelligence workspace with historical EGX analytics, evidence-grounded reporting and human review.",
  icons: { icon: "/favicon.svg" },
};

export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return <html lang="en"><body>{children}</body></html>;
}
