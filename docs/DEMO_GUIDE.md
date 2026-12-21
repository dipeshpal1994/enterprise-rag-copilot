# Interview Demo Guide: Enterprise RAG Knowledge Copilot

## Objective

Demonstrate a credible product and engineering story in 12–15 minutes: problem, architecture, working workflow, code quality, cloud deployment, safety, observability, scaling and trade-offs. Rehearse from a clean terminal and use synthetic data.

## Before the interview

1. Run `make test`, `make lint`, `make frontend-check`.
2. Run `docker compose up -d --build` and `python scripts/smoke_test.py`.
3. Open the UI, API docs, architecture guide and one key source file in separate tabs.
4. Reset demo state by restarting the backend.
5. Prepare a fallback screenshot or recorded response, but lead with the live system.
6. Verify no credentials, personal data, unrelated browser tabs or noisy notifications are visible.

## Suggested narrative

**Minute 0–2 — problem and requirements.** Explain secure, tenant-isolated enterprise knowledge retrieval with grounded answers and citations. State users, business outcome, trust boundary and one latency/availability/quality SLO.

**Minute 2–4 — architecture.** Trace browser → FastAPI → domain service → managed provider/data/queue boundary → telemetry. Explain why the local adapter is deterministic and how production uses S3, SQS, ECS Fargate, Amazon Bedrock, OpenSearch Serverless, DynamoDB, KMS, CloudWatch and X-Ray or Blob Storage, Service Bus, Container Apps, Azure OpenAI, Azure AI Search, Cosmos DB, Key Vault and Azure Monitor.

**Minute 4–8 — live workflow.** Run the curl sequence in `GETTING_STARTED.md` or perform the same steps in the UI. Explain validation, authentication, state transition and expected evidence. The query returns `grounded: true` and at least one citation pointing to `refund-policy`.

**Minute 8–10 — code and tests.** Show one Pydantic model, route, domain method and test. Explain separation of concerns and how you would implement a vector-store adapter, background ingestion worker, evaluation dataset, reranker and authorization filter.

**Minute 10–12 — production depth.** Discuss empty retrieval, stale indexes, embedding-version mismatch, prompt injection in documents, missing citations and cross-tenant retrieval. Show the production checklist, one alert and rollback approach. Mention evaluation metrics: context precision, context recall, answer faithfulness, citation correctness, answer relevance and tenant-leakage rate.

**Minute 12–15 — scale and trade-offs.** Discuss document size, ingestion throughput, chunk count, concurrent query rate, top-k, index size and model token rate. Compare AWS/Azure mapping, synchronous versus asynchronous processing, managed service versus portability, cost versus quality and consistency versus availability.

## Questions you should answer crisply

- What is real locally and what is a documented production boundary?
- Why FastAPI and Next.js? Where would they stop being sufficient?
- How are identity, tenant isolation, secrets and sensitive data handled?
- What makes retries safe? Where are idempotency keys stored?
- How do you measure software reliability separately from AI quality?
- How do you prevent a model from taking an unauthorized consequential action?
- Which dependency dominates latency and cost, and how do you control it?
- What happens during a provider outage or bad model release?
- How do you deploy, observe, canary and roll back?
- What would you build next with two more weeks?

## Honest positioning

Say: “The repository runs end to end using deterministic local adapters, which keeps the demonstration reproducible and the test suite reliable. The production architecture and provider boundaries are implemented as an engineering plan; a real launch would provision and validate organization-specific identity, networking, persistence, managed AI services, evaluation gates and operational ownership.”

Do not claim unmeasured latency, users, accuracy or savings. Convert suggested resume bullets into quantified claims only after running deployments and retaining evidence.

## Resume bullet template

“Designed and implemented a full-stack Enterprise RAG Knowledge Copilot using Python/FastAPI and Next.js, with automated tests, Docker/Kubernetes, AWS/Azure infrastructure foundations, AI evaluation, security controls, observability and rollback runbooks; demonstrated ingest a document, split and index its content, retrieve tenant-scoped evidence, and return a cited answer.”

Add verified scale, quality and outcome numbers when available.
