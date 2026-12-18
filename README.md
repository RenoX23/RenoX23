<img src="./assets/runtime-header.svg" alt="Renold Stephen R, Agentic AI and applied ML. Terminal showing a LangGraph conditional routing excerpt." width="100%">

I build agent workflows, evaluate models against baselines, and deploy the systems around them. My work combines **Applied AI, backend engineering, and cloud infrastructure**.

[Agent execution](#agent-execution) · [Selected systems](#selected-systems) · [Engineering stack](#engineering-stack) · [Contact](#contact)

## Agent execution

### [ResolveOps Agent](https://github.com/RenoX23/ResolveOps-Agent)

A LangGraph support agent with typed tools, PostgreSQL checkpoints, and a simulated refund ledger. Deterministic rules decide refund eligibility. An operator must approve a proposed refund, and the write path locks and rechecks the order and policy before recording it.

<img src="./assets/agent-graph.svg" alt="ResolveOps flow: triage, interrupt for approval, revalidate the order and policy, then write to a simulated ledger. Rejections and changed evidence do not write." width="100%">

The approval node pauses at this line. LangGraph resumes the node with the operator's decision.

```python
choice = cast(Decision, interrupt("refund_approval_required"))
```

**Measured trade-off.** Hosted intake passed **32/36** paired synthetic cases versus **23/36** for the rules baseline. Its p95 API step took **732 ms** versus **192 ms** for rules. Two incorrect proposals remained pending and produced zero ledger entries.

[Workflow source](https://github.com/RenoX23/ResolveOps-Agent/blob/main/src/resolveops/workflow.py) · [Evaluation](https://github.com/RenoX23/ResolveOps-Agent/blob/main/docs/evaluation.md) · [Live simulation](https://resolveops-agent.vercel.app/)

<details>
<summary><strong>Run locally</strong></summary>

```sh
git clone https://github.com/RenoX23/ResolveOps-Agent.git
cd ResolveOps-Agent
docker compose up --build --wait
```

Open [localhost:8000](http://localhost:8000). See the [project README](https://github.com/RenoX23/ResolveOps-Agent#run-locally) for setup and test commands.

</details>

## Selected systems

- **[EvalGate-SLM](https://github.com/RenoX23/EvalGate-SLM)** compares model and prompt changes against a rules baseline, retains raw outputs, and gates releases. The 120B model reached **92.5% joint exact match on 200 held-out synthetic rows** and still missed **7/50 adversarial cases**. [Recorded results](https://github.com/RenoX23/EvalGate-SLM/blob/main/docs/results.md)
- **[FinAudit-RAG](https://github.com/RenoX23/FinAudit-rag)** answers questions about financial filings with PDF-page citations and traceable calculations. The **120-case fixed-corpus regression set** informed development and recorded **two false answers** and **three abstentions on answerable questions**. [Regression report](https://github.com/RenoX23/FinAudit-rag/blob/main/evals/results/2026-11-28/README.md)
- **[IssueLens](https://github.com/RenoX23/issuelens-ai)** classifies GitHub issues and retrieves documentation for review. TF-IDF with logistic regression scored **0.749 macro-F1** on 299 validation issues, ahead of BERT-tiny with LoRA at **0.408** on the same split.
- **[KubeIQ](https://github.com/RenoX23/kubeiq-ops-agent)** prototypes Kubernetes diagnostics on a local Kind cluster using Prometheus, Isolation Forest, and runbook retrieval.

[![ResolveOps CI](https://github.com/RenoX23/ResolveOps-Agent/actions/workflows/foundation.yml/badge.svg?branch=main)](https://github.com/RenoX23/ResolveOps-Agent/actions/workflows/foundation.yml)
[![EvalGate CI](https://github.com/RenoX23/EvalGate-SLM/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/RenoX23/EvalGate-SLM/actions/workflows/ci.yml)
[![FinAudit CI](https://github.com/RenoX23/FinAudit-rag/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/RenoX23/FinAudit-rag/actions/workflows/ci.yml)

<details>
<summary><strong>Other engineering work</strong></summary>

- [InvoiceMatch](https://github.com/RenoX23/invoicematch-document-ai) · Invoice reconciliation with persisted review decisions and a rules-versus-model comparison on 12 synthetic PDFs.
- [IndicCompliance](https://github.com/RenoX23/regulatory-compliance-hybrid-rag) · Dense and BM25 retrieval over a selected official RBI and SEBI corpus.
- [Payment Fraud Detection](https://github.com/RenoX23/realtime-payment-fraud-redis) · Synthetic risk scoring with LightGBM and a Redis feature store.
- [SaaS Churn Early Warning](https://github.com/RenoX23/saas-churn-early-warning-mlops) · Risk scoring, SHAP explanations, and drift checks.
- [Job Market Intelligence](https://github.com/RenoX23/job-market-intelligence) · A Python pipeline with PostgreSQL and Power BI.

</details>

## Engineering stack

- **Agentic AI & backend** · Python, FastAPI, LangGraph, LangChain, Groq, React, and TypeScript.
- **Evaluation & applied ML** · Regression gates, scikit-learn, PyTorch, LightGBM, XGBoost, SHAP, Evidently AI, Hugging Face Transformers, and PEFT/LoRA.
- **Retrieval & data** · BM25, BGE reranking, pgvector, ChromaDB, PostgreSQL, Redis, DuckDB, pandas, NumPy, Kafka, and Spark.
- **Cloud & observability** · Docker Compose, Kubernetes, Kind, Terraform, AWS, IBM Kubernetes Service, Prometheus, Grafana, GitHub Actions, and Jenkins.

## Experience & research

Built and benchmarked GapIQ at **Mesanite (IIIC)**. Worked on cloud infrastructure, Kubernetes, and observability at **C-DAC** and **IBM Cloud**.

M.Tech Computer Science at **CHRIST University**. Research interests include explainable log anomaly detection, anomaly quarantine in cloud ETL, and SLA–carbon trade-offs in Kubernetes autoscaling. Co-author of [Real-Time Object Detection System Using YOLO and Raspberry Pi](https://ijirt.org/Article?manuscript=178465).

## Contact

Bengaluru, India · [LinkedIn](https://www.linkedin.com/in/renoldstephen/) · [Email](mailto:renoldstephen23@gmail.com)
