<img src="./assets/profile-shell.svg" alt="RenoX23 in pixel lettering. Renold Stephen R, Applied AI and Agentic Systems, in an animated terminal profile lookup." width="100%">

[Whoami](#whoami) · [AI domains](#ai-domains) · [Research](#research) · [Achievements](#achievements) · [Project index](#project-index) · [Stack](#stack) · [Portfolio](https://renox23-portfolio-dev.vercel.app/)

## Whoami

```text
renox23:~$ whoami
Renold Stephen R

focus       Agentic AI | GenAI | Applied ML
background  Backend engineering | Cloud | DevOps
current     M.Tech Computer Science, CHRIST University
```

I build AI systems from model evaluation through deployment. I’m particularly interested in how agents make decisions, when they should hand off to a person, and how to catch regressions before a change ships.

My experience includes NLP matching research at **Mesanite (IIIC)**, AWS and Kubernetes infrastructure at **C-DAC**, and container deployment and monitoring on **IBM Cloud**.

## AI domains

<img src="./assets/domain-bus.svg" alt="Animated terminal lookup: Agent systems, model evaluation, applied machine learning, and ML infrastructure." width="100%">

- **Agentic AI** · Typed tools, state and checkpointing, bounded actions, human approval, and auditable outcomes.
- **GenAI and evaluation** · Prompt and model comparisons, regression gates, failure replay, retrieval and reranking, and evidence-backed answers.
- **Applied ML** · Feature engineering, classification, anomaly detection, explainability, drift, and comparing simpler models against more complex alternatives.
- **AI infrastructure** · Serving APIs, model and application telemetry, Docker, Kubernetes, reproducible infrastructure, and automated delivery.

## Research

| Work | Status |
| --- | --- |
| Explainable log anomaly detection | M.Tech dissertation research on adaptive detection and interpretable signals |
| Anomaly detection and quarantine in cloud-native ETL | Presented at **ADCIS 2026** |
| SLA–carbon trade-offs in Kubernetes autoscaling | Presented at **ICSISCET 2026** |
| Real-time object detection with YOLO and Raspberry Pi | Co-authored [IJIRT paper](https://ijirt.org/Article?manuscript=178465) |

## Achievements

- Co-author and co-owner of a 2026 Indian copyright registration for work on multimodal, explainable pill recognition.
- Claude Academy credentials in [Claude Code](https://academy.claude.com/verify/0945ed0973258bacb8d1fc0510e28006) and [effective human–agent teams](https://academy.claude.com/verify/d82a6d93d20f16208771c998a16a806e).

## Project index

- **[EvalGate-SLM](https://github.com/RenoX23/EvalGate-SLM)** · LLM evaluation and release gates. **92.5% joint exact match** across 200 held-out synthetic cases for the 120B model, including **7/50 adversarial misses**. [Results](https://github.com/RenoX23/EvalGate-SLM/blob/main/docs/results.md)
- **[ResolveOps Agent](https://github.com/RenoX23/ResolveOps-Agent)** · Human approval for simulated refunds. Hosted intake passed **32/36** paired synthetic cases versus **23/36** for rules. [Evaluation](https://github.com/RenoX23/ResolveOps-Agent/blob/main/docs/evaluation.md)
- **[FinAudit-RAG](https://github.com/RenoX23/FinAudit-rag)** · Financial document QA with page citations and calculations. The 120-case fixed regression set exposed two false answers and three abstentions on answerable cases. [Report](https://github.com/RenoX23/FinAudit-rag/blob/main/evals/results/2026-11-28/README.md)
- **[IssueLens](https://github.com/RenoX23/issuelens-ai)** · GitHub issue classification. TF-IDF with logistic regression scored **0.749** validation macro-F1 versus **0.408** for BERT-tiny with LoRA on 299 issues.
- **[KubeIQ](https://github.com/RenoX23/kubeiq-ops-agent)** · Kubernetes diagnostics combining Prometheus metrics, Isolation Forest, and runbook retrieval.

<details>
<summary><strong>Additional repositories and terminal lookup</strong></summary>

- [InvoiceMatch](https://github.com/RenoX23/invoicematch-document-ai) · Document reconciliation and reviewer decisions.
- [IndicCompliance](https://github.com/RenoX23/regulatory-compliance-hybrid-rag) · Hybrid retrieval over official RBI and SEBI documents.
- [Payment Fraud](https://github.com/RenoX23/realtime-payment-fraud-redis) · Learning-based risk scoring and Redis velocity features.
- [SaaS Churn](https://github.com/RenoX23/saas-churn-early-warning-mlops) · Account risk, SHAP explanations, and drift checks.
- [Job Market Intelligence](https://github.com/RenoX23/job-market-intelligence) · Python ingestion, PostgreSQL, and Power BI.

```sh
gh repo list RenoX23 --visibility public --limit 10
gh repo view RenoX23/EvalGate-SLM --json name,description,pushedAt,url
```

</details>

[![EvalGate CI](https://github.com/RenoX23/EvalGate-SLM/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/RenoX23/EvalGate-SLM/actions/workflows/ci.yml)
[![ResolveOps CI](https://github.com/RenoX23/ResolveOps-Agent/actions/workflows/foundation.yml/badge.svg?branch=main)](https://github.com/RenoX23/ResolveOps-Agent/actions/workflows/foundation.yml)
[![FinAudit CI](https://github.com/RenoX23/FinAudit-rag/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/RenoX23/FinAudit-rag/actions/workflows/ci.yml)

## Stack

### Languages and APIs

![Python, TypeScript, FastAPI, and React](https://skillicons.dev/icons?i=python,ts,fastapi,react&theme=dark)

Python · SQL · TypeScript · FastAPI · React · Streamlit

### Agents and retrieval

![LangGraph](https://img.shields.io/badge/LangGraph-211B34?style=flat-square&logo=langchain&logoColor=9EEAD0)
![Hugging Face](https://img.shields.io/badge/Hugging%20Face-211B34?style=flat-square&logo=huggingface&logoColor=F6B983)
![Groq](https://img.shields.io/badge/Groq-211B34?style=flat-square&logo=groq&logoColor=C4ACFF)
![PEFT / LoRA](https://img.shields.io/badge/PEFT%20%2F%20LoRA-211B34?style=flat-square)
![pgvector](https://img.shields.io/badge/pgvector-211B34?style=flat-square&logo=postgresql&logoColor=9EEAD0)

LangGraph · LangChain · Groq · Hugging Face Transformers · PEFT/LoRA · BM25 · BGE · pgvector · ChromaDB · Ragas

### ML and evaluation

![PyTorch and scikit-learn](https://skillicons.dev/icons?i=pytorch,scikitlearn&theme=dark)

![LightGBM](https://img.shields.io/badge/LightGBM-211B34?style=flat-square)
![SHAP](https://img.shields.io/badge/SHAP-211B34?style=flat-square)
![Evidently AI](https://img.shields.io/badge/Evidently%20AI-211B34?style=flat-square)
![MLflow](https://img.shields.io/badge/MLflow-211B34?style=flat-square&logo=mlflow&logoColor=9EEAD0)
![SciPy](https://img.shields.io/badge/SciPy-211B34?style=flat-square&logo=scipy&logoColor=C4ACFF)

PyTorch · scikit-learn · LightGBM · XGBoost · Isolation Forest · TF-IDF · SHAP · Evidently AI · MLflow · SciPy

### Data and analytics

![PostgreSQL, Redis, MySQL, MongoDB, and Kafka](https://skillicons.dev/icons?i=postgres,redis,mysql,mongodb,kafka&theme=dark)

![DuckDB](https://img.shields.io/badge/DuckDB-211B34?style=flat-square&logo=duckdb&logoColor=F6B983)
![pandas](https://img.shields.io/badge/pandas-211B34?style=flat-square&logo=pandas&logoColor=C4ACFF)
![NumPy](https://img.shields.io/badge/NumPy-211B34?style=flat-square&logo=numpy&logoColor=9EEAD0)
![Apache Spark](https://img.shields.io/badge/Apache%20Spark-211B34?style=flat-square&logo=apachespark&logoColor=F6B983)
![Power BI](https://img.shields.io/badge/Power%20BI-211B34?style=flat-square)

PostgreSQL · Redis · DuckDB · MySQL · MongoDB · pandas · NumPy · Kafka · Spark · Power BI · DAX

### Cloud and delivery

![Linux, Docker, Kubernetes, Terraform, AWS, GitHub Actions, Jenkins, Prometheus, and Grafana](https://skillicons.dev/icons?i=linux,docker,kubernetes,terraform,aws,githubactions,jenkins,prometheus,grafana&perline=5&theme=dark)

![Argo CD](https://img.shields.io/badge/Argo%20CD-211B34?style=flat-square&logo=argo&logoColor=F6B983)

Linux · Docker · Kubernetes · Kind · HPA · Terraform · AWS · IBM Kubernetes Service · GitHub Actions · Jenkins · Argo CD · Prometheus · Grafana

## Contact

**Bengaluru, India** · [Portfolio](https://renox23-portfolio-dev.vercel.app/) · [LinkedIn](https://www.linkedin.com/in/renoldstephen/) · [Email](mailto:renoldstephen23@gmail.com) · [GitHub activity](https://github.com/RenoX23?tab=repositories)
