<img src="./assets/workbench.svg" alt="Renold Stephen R — AI systems, Applied AI, and GenAI. A pixel-art rooftop workbench with an animated terminal cursor." width="100%">

I build **AI systems across applied ML and GenAI**, from model experiments and evaluation pipelines to APIs and agent workflows. My cloud and DevOps background carries that work into containers, CI/CD, and monitored deployments.

[Selected work](#selected-work) · [Engineering stack](#engineering-stack) · [More work](#more-work) · [Contact](#contact)

## Selected work

<img src="./assets/workbench-flow.svg" alt="Build models and APIs, evaluate against baselines, and operate with deployments and monitoring" width="100%">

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

### Applied AI & GenAI

![Python, FastAPI, and React](https://skillicons.dev/icons?i=python,fastapi,react&theme=dark)

- **Agents and inference** · Python, FastAPI, LangGraph, LangChain, Groq, and React.
- **Evaluation and adaptation** · Prompt and model comparisons, regression gates, Hugging Face Transformers, BERT-tiny, and PEFT/LoRA.
- **Retrieval and reranking** · BM25, dense retrieval, BGE cross-encoders, pgvector, and ChromaDB. Earlier IndicCompliance experiments used Ragas.

### Applied ML & MLOps

![scikit-learn and PyTorch](https://skillicons.dev/icons?i=scikitlearn,pytorch&theme=dark)

- **Modeling** · scikit-learn, PyTorch, LightGBM, XGBoost, Isolation Forest, and TF-IDF.
- **Monitoring and explainability** · SHAP, Evidently AI, KS tests, Population Stability Index (PSI), and SciPy.

### Data & analytics

![PostgreSQL, Redis, and Kafka](https://skillicons.dev/icons?i=postgres,redis,kafka&theme=dark)

- **Data and features** · SQL, PostgreSQL, DuckDB, Redis sorted sets (ZSETs), pandas, and NumPy.
- **Pipelines and analysis** · Kafka and Spark for fault-injection research, Power BI and DAX for analytics, and Streamlit for ML prototypes.

### Cloud, delivery & observability

![Docker, Kubernetes, Terraform, AWS, Jenkins, Prometheus, Grafana, and GitHub Actions](https://skillicons.dev/icons?i=docker,kubernetes,terraform,aws,jenkins,prometheus,grafana,githubactions&perline=4&theme=dark)

- **Infrastructure** · Linux, Docker, Docker Compose, Kubernetes, Kind, HPA, AWS, Terraform, and IBM Kubernetes Service.
- **CI and monitoring** · GitHub Actions, Jenkins, Prometheus, and Grafana.

**Additional tools** · MLflow, Argo CD, MySQL, and MongoDB.

## More work

- **[KubeIQ](https://github.com/RenoX23/kubeiq-ops-agent)** · Kubernetes diagnostics prototype using Prometheus, Isolation Forest, and runbook retrieval on a local Kind cluster.
- **[Payment Fraud Detection](https://github.com/RenoX23/realtime-payment-fraud-redis)** · Synthetic payment risk scoring with LightGBM and an online Redis feature store.
- **[SaaS Churn Early Warning](https://github.com/RenoX23/saas-churn-early-warning-mlops)** · Account risk scoring with LightGBM, SHAP explanations, and drift checks.
- **[InvoiceMatch](https://github.com/RenoX23/invoicematch-document-ai)** · Invoice-to-purchase-order reconciliation. Rules stayed the default after matching the model's decisions on 12 synthetic PDFs.
- **[IssueLens](https://github.com/RenoX23/issuelens-ai)** · GitHub issue classification and documentation retrieval. TF-IDF with logistic regression scored 0.749 validation macro-F1, ahead of the BERT-tiny with LoRA comparison on the same 299 issues.
- **[IndicCompliance](https://github.com/RenoX23/regulatory-compliance-hybrid-rag)** · Hybrid retrieval over selected official RBI and SEBI documents, with source-page links.
- **[Job Market Intelligence](https://github.com/RenoX23/job-market-intelligence)** · A data pipeline from Python web scraping to PostgreSQL and a Power BI dashboard.

## Experience & research

I built and benchmarked the GapIQ NLP matching system at **Mesanite (IIIC)**. At **C-DAC** and **IBM Cloud**, I worked on cloud infrastructure, Kubernetes deployment, autoscaling, and monitoring.

I’m pursuing an **M.Tech in Computer Science at CHRIST University**, with research on explainable log anomaly detection. In 2026, I presented work on anomaly detection in cloud-native ETL at ADCIS and SLA–carbon trade-offs in Kubernetes autoscaling at ICSISCET. I also co-authored [Real-Time Object Detection System Using YOLO and Raspberry Pi](https://ijirt.org/Article?manuscript=178465).

## GitHub activity

<picture>
  <source media="(prefers-color-scheme: dark) and (prefers-reduced-motion: no-preference)" srcset="https://raw.githubusercontent.com/RenoX23/RenoX23/output/github-snake-dark.svg">
  <source media="(prefers-reduced-motion: no-preference)" srcset="https://raw.githubusercontent.com/RenoX23/RenoX23/output/github-snake.svg">
  <img src="https://img.shields.io/github/followers/RenoX23?style=flat-square&amp;label=GitHub%20followers" alt="RenoX23 GitHub activity">
</picture>

The contribution animation is refreshed by [GitHub Actions](https://github.com/RenoX23/RenoX23/actions/workflows/snake.yml). [See contribution history](https://github.com/RenoX23#contribution-activity).

## Contact

[![LinkedIn](https://img.shields.io/badge/LinkedIn-263650?style=flat-square)](https://www.linkedin.com/in/renoldstephen/)
[![Email Renold](https://img.shields.io/badge/Email-263650?style=flat-square&logo=gmail&logoColor=F5C475)](mailto:renoldstephen23@gmail.com)
![Based in Bengaluru, India](https://img.shields.io/badge/Bengaluru%2C%20India-263650?style=flat-square&logo=openstreetmap&logoColor=F5C475)
