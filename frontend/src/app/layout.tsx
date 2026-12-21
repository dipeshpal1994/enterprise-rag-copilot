import "./globals.css";
export const metadata = { title: "Enterprise RAG Knowledge Copilot", description: "Secure multi-tenant document ingestion, hybrid retrieval, grounded answers, citations, and evaluation." };
export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) { return <html lang="en"><body>{children}</body></html>; }
