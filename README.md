<img src="./assets/workbench.svg" alt="Renold Stephen R, Applied AI and GenAI engineering in Bengaluru. A rain-lit rooftop workbench at dusk." width="100%">

I build **Applied AI systems** for document analysis and support operations. I work across LLM evaluation, approval-gated agents, and cited retrieval, with a background in cloud infrastructure and DevOps.

[Selected work](#selected-work) · [Engineering stack](#engineering-stack) · [LinkedIn](https://www.linkedin.com/in/renoldstephen/) · [Email](mailto:renoldstephen23@gmail.com)

## Selected work

<img src="./assets/workbench-flow.svg" alt="Evaluate model releases, approve agent actions, and cite source evidence" width="100%">

### [EvalGate-SLM](https://github.com/RenoX23/EvalGate-SLM)

Compares LLM and prompt changes before release on support-ticket triage. It keeps the exact outputs for failure replay and applies a regression gate to candidates.

**Recorded result.** The 120B configuration reached **92.5% joint exact match on 200 held-out synthetic cases**. It passed the aggregate gate and still missed 7 of 50 adversarial cases.

[Recorded results](https://github.com/RenoX23/EvalGate-SLM/blob/main/docs/results.md) · [Architecture](https://github.com/RenoX23/EvalGate-SLM/blob/main/docs/architecture.md)

[![EvalGate-SLM CI status](https://github.com/RenoX23/EvalGate-SLM/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/RenoX23/EvalGate-SLM/actions/workflows/ci.yml)

### [ResolveOps Agent](https://github.com/RenoX23/ResolveOps-Agent)

Triages support tickets, checks refund policy, and pauses for human approval before a simulated refund can reach the ledger.

**Recorded result.** Model intake passed **32 of 36 paired synthetic cases**, versus **23 of 36** for rules. Two incorrect refund proposals were stopped before the ledger.

[Evaluation](https://github.com/RenoX23/ResolveOps-Agent/blob/main/docs/evaluation.md) · [Open demo](https://resolveops-agent.vercel.app/)

[![ResolveOps Agent workflow status](https://github.com/RenoX23/ResolveOps-Agent/actions/workflows/foundation.yml/badge.svg?branch=main)](https://github.com/RenoX23/ResolveOps-Agent/actions/workflows/foundation.yml)

### [FinAudit-RAG](https://github.com/RenoX23/FinAudit-rag)

Answers questions about Indian financial filings and regulatory documents with PDF-page citations, traceable calculations, and abstention when evidence is missing.

**Recorded result.** On a **120-case fixed-corpus regression benchmark** used during development, the system gave two false answers and abstained on three answerable cases.

[Regression report](https://github.com/RenoX23/FinAudit-rag/blob/main/evals/results/2026-11-28/README.md) · [Local setup](https://github.com/RenoX23/FinAudit-rag/blob/main/docs/local-setup.md)

[![FinAudit-RAG CI status](https://github.com/RenoX23/FinAudit-rag/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/RenoX23/FinAudit-rag/actions/workflows/ci.yml)

## Engineering stack

![Python, FastAPI, PostgreSQL, Docker, Kubernetes, Terraform, and Prometheus](https://skillicons.dev/icons?i=python,fastapi,postgres,docker,kubernetes,terraform,prometheus&theme=dark)

- **Applied AI and backend** · Python, FastAPI, LangGraph, Groq, scikit-learn, PostgreSQL and pgvector.
- **Delivery and observability** · Docker, Kubernetes, Terraform, AWS, Prometheus, Grafana, and GitHub Actions.

## More work

- **[InvoiceMatch](https://github.com/RenoX23/invoicematch-document-ai)** · Invoice-to-purchase-order reconciliation. Rules stayed the default after matching the model's decisions on 12 synthetic PDFs.
- **[IssueLens](https://github.com/RenoX23/issuelens-ai)** · GitHub issue classification and documentation retrieval. TF-IDF with logistic regression scored 0.749 validation macro-F1, ahead of the BERT-tiny with LoRA comparison on the same 299 issues.
- **[IndicCompliance](https://github.com/RenoX23/regulatory-compliance-hybrid-rag)** · Hybrid retrieval over selected official RBI and SEBI documents, with source-page links.

## Experience & research

I built and benchmarked the GapIQ NLP matching system at **Mesanite (IIIC)**. At **C-DAC** and **IBM Cloud**, I worked on cloud infrastructure, Kubernetes deployment, autoscaling, and monitoring.

I’m pursuing an **M.Tech in Computer Science at CHRIST University, Bengaluru**, with research on explainable log anomaly detection. In 2026, I presented work on anomaly detection in cloud-native ETL at ADCIS and SLA–carbon trade-offs in Kubernetes autoscaling at ICSISCET. I also co-authored [Real-Time Object Detection System Using YOLO and Raspberry Pi](https://ijirt.org/Article?manuscript=178465).

## GitHub activity

<picture>
  <source media="(prefers-color-scheme: dark) and (prefers-reduced-motion: no-preference)" srcset="https://raw.githubusercontent.com/RenoX23/RenoX23/output/github-snake-dark.svg">
  <source media="(prefers-reduced-motion: no-preference)" srcset="https://raw.githubusercontent.com/RenoX23/RenoX23/output/github-snake.svg">
  <img src="https://img.shields.io/github/followers/RenoX23?style=flat-square&amp;label=GitHub%20followers" alt="RenoX23 GitHub activity">
</picture>

The contribution animation is refreshed by [GitHub Actions](https://github.com/RenoX23/RenoX23/actions/workflows/snake.yml). [See contribution history](https://github.com/RenoX23#contribution-activity).
