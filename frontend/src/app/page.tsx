"use client";

import { FormEvent, useState } from "react";

const sample = `{"question":"What is the refund policy?","tenant_id":"demo","top_k":3}`;

export default function Home() {
  const [payload, setPayload] = useState(sample);
  const [result, setResult] = useState("Run a request to inspect the response.");
  const [loading, setLoading] = useState(false);

  async function submit(event: FormEvent) {
    event.preventDefault();
    setLoading(true);
    try {
      const response = await fetch(`${process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000"}/v1/query`, {
        method: "POST",
        headers: { "content-type": "application/json", "x-api-key": "local-development-key" },
        body: payload,
      });
      const body = await response.json();
      setResult(JSON.stringify(body, null, 2));
    } catch (error) {
      setResult(JSON.stringify({ error: String(error) }, null, 2));
    } finally { setLoading(false); }
  }

  return <main>
    <header><span className="badge">AI PORTFOLIO</span><h1>Enterprise RAG Knowledge Copilot</h1><p>Secure multi-tenant document ingestion, hybrid retrieval, grounded answers, citations, and evaluation.</p></header>
    <section className="grid">
      <form className="card" onSubmit={submit}>
        <h2>API Workbench</h2><label htmlFor="payload">JSON request</label>
        <textarea id="payload" value={payload} onChange={event => setPayload(event.target.value)} rows={15} />
        <button disabled={loading}>{loading ? "Running…" : "Ask Copilot"}</button>
      </form>
      <article className="card"><h2>Result</h2><pre>{result}</pre></article>
    </section>
    <section className="card architecture"><h2>Production design</h2><p>FastAPI, Next.js, RAG, embeddings, hybrid search, reranking, citations, evaluation, multi-tenancy, async ingestion.</p><p><strong>AWS:</strong> S3, SQS, ECS Fargate, Bedrock, OpenSearch Serverless, DynamoDB, KMS, CloudWatch.</p><p><strong>Azure:</strong> Blob Storage, Service Bus, Container Apps, Azure OpenAI, AI Search, Cosmos DB, Key Vault, Azure Monitor.</p></section>
  </main>;
}
