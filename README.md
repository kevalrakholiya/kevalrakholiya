<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/banner-light.svg">
  <img alt="Keval Rakholiya — Data Engineer, AI Engineer, BI Developer" src="assets/banner-dark.svg" width="100%">
</picture>

<br><br>

<a href="https://kevalrakholiya.com"><img src="assets/btn-portfolio.svg" alt="Portfolio" height="34"></a>&nbsp;
<a href="https://www.linkedin.com/in/kevalrakholiya/"><img src="assets/btn-linkedin.svg" alt="LinkedIn" height="34"></a>&nbsp;
<a href="mailto:kevalrakholiya07@gmail.com"><img src="assets/btn-email.svg" alt="Email" height="34"></a>&nbsp;
<a href="https://kevalrakholiya.com/resume.pdf"><img src="assets/btn-resume.svg" alt="Resume" height="34"></a>

</div>

<br>

## 👋 About me

I'm a **data engineer and analyst with 3+ years of experience** building the pipelines, data models and warehouses that turn messy, multi-source data into reliable, analytics-ready datasets. Today I'm a **Senior Data Analyst at [Century Group](https://www.century-group.com)**, where I own the data platform behind recruiting and operations reporting.

I work across the whole path from raw data to decisions:

- **Data engineering**: ETL/ELT in Python, SQL and Spark; layered (raw → clean → reporting) and star-schema models on **Snowflake, Databricks, Redshift and PostgreSQL**; data quality gates at every stage.
- **AI engineering**: LLM workflows on **Anthropic Claude and OpenAI** that pull structured data out of resumes and documents, RAG over vector stores, and AI automation that replaces manual work.
- **Business intelligence**: **Power BI and Tableau** dashboards, KPI definitions and data dictionaries that business teams trust and actually use.

🏅 **AWS Certified Data Engineer – Associate** · 🎓 B.S. Management Information Systems, CSULB · 📍 Los Angeles, CA

<br>

## 📈 Impact at a glance

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/impact-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/impact-light.svg">
  <img alt="12+ production ETL/ELT pipelines; 25+ analytical tables in one source of truth; 90%+ field-level accuracy on LLM document extraction; about 50% fewer ad-hoc reporting requests" src="assets/impact-dark.svg" width="100%">
</picture>

| | Outcome | Where |
|:-:|---|---|
| ⏱️ | Replaced **4–6 hrs/week** of manual work with automated jobs that run in **under 10 minutes** | Century Group |
| 🎯 | Improved data completeness and accuracy by **~35%** with automated checks across 30+ tables | Century Group |
| 🧭 | Improved marketing attribution accuracy by **35%** by unifying Adobe Analytics, GA4, CRM and sales data | Genesis Motor America |
| 📉 | Cut manual reporting effort by **60%** after moving Excel/CSV reporting to a Snowflake warehouse | Genesis Motor America |
| ✅ | Reduced reporting errors by **35%** with a Python/SQL validation framework | Traffic Management Inc. |
| 💰 | Improved marketing ROI by **15%** with RFM customer segmentation in Redshift | Traffic Management Inc. |

<br>

## 🧰 Tech stack

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/stack-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/stack-light.svg">
  <img alt="Tech stack. Data engineering and cloud: Python, SQL, Apache Spark and PySpark, Databricks, Snowflake, AWS, Amazon Redshift, Amazon S3, PostgreSQL, SQL Server, BigQuery, Apache Airflow, dbt, Informatica, Apache NiFi, Talend, Docker, Git. AI and LLM engineering: Anthropic Claude, OpenAI API, LangChain, RAG pipelines, ChromaDB, Pinecone, vector embeddings, prompt engineering, LLM document extraction, AI automation workflows, Hugging Face, fine-tuning. Machine learning and data science: pandas, NumPy, scikit-learn, TensorFlow and Keras, PyTorch, XGBoost, MLflow, SageMaker, SHAP, Jupyter, R, Streamlit, Flask. Business intelligence and analytics: Power BI, DAX, Tableau, Looker, Excel and VBA, SSIS, Google Analytics 4, Adobe Analytics, star-schema modeling, KPI design, A/B testing." src="assets/stack-dark.svg" width="100%">
</picture>

<br>

## 🏗️ How I build data platforms

The pattern behind most of what I ship: every source lands raw, passes quality gates, and is modeled once so BI, AI and ML all read the same trusted tables.

```mermaid
flowchart LR
    subgraph S[Sources]
        A1[ATS / CRM]
        A2[REST APIs<br/>GA4 · Adobe]
        A3[Files · PDFs<br/>Resumes]
    end
    subgraph I[Ingest & Transform]
        B1[Python · SQL<br/>Spark on Databricks]
        B2[LLM extraction<br/>Claude · OpenAI]
    end
    subgraph W[Warehouse · Snowflake]
        C1[(raw)] --> C2[(clean)] --> C3[(reporting)]
    end
    Q{{Data quality gates<br/>schema · nulls · dupes · RI}}
    subgraph O[Serve]
        D1[Power BI / Tableau]
        D2[AI assistants · RAG]
        D3[ML models]
    end
    A1 --> B1
    A2 --> B1
    A3 --> B2
    B1 --> C1
    B2 --> C1
    C2 -.-> Q -.-> C3
    C3 --> D1
    C3 --> D2
    C3 --> D3
```

<br>

## 🚀 Featured projects

<table>
<tr>
<td width="50%" valign="top">

### 🧠 [People Intelligence Engine](https://github.com/kevalrakholiya/People_Intelligence_Engine)
End-to-end HR analytics platform on 1,470 employees: a Python data-prep pipeline feeds a **scikit-learn attrition model** served through a **Flask REST API**, powering a live web dashboard and a Tableau workbook with per-employee turnover risk.

`Python` `scikit-learn` `Flask` `Docker` `pytest` `CI`
<br>[**Live demo →**](https://people-intelligence-engine.onrender.com/)

</td>
<td width="50%" valign="top">

### 🛒 [Predictive & Prescriptive Analytics Engine](https://github.com/kevalrakholiya/Predictive_and_Prescriptive_Analytics_Engine)
Data warehouse and analytics solution on 100k+ Brazilian e-commerce orders: **Pentaho ETL** into a **PostgreSQL star schema**, then descriptive, predictive (satisfaction model) and prescriptive (delivery and warehouse optimization) analytics in **Power BI**. 41 automated data-quality checks run against a real Postgres database in CI.

`ETL` `PostgreSQL` `Data Quality` `Power BI` `CI`

</td>
</tr>
<tr>
<td width="50%" valign="top">

### 📈 [Stock Price Forecasting](https://github.com/kevalrakholiya/Stock_Price_Forecasting)
Hybrid time-series forecaster: an **LSTM** learns market trends and **ARIMA** models its residuals, cutting the LSTM's walk-forward RMSE by **39–66%**, benchmarked honestly against naive and ARIMA baselines.

`TensorFlow / Keras` `LSTM` `ARIMA` `Backtesting` `CI`

</td>
<td width="50%" valign="top">

### 🚗 [Vehicle Sales ETL & BI Dashboard](https://github.com/kevalrakholiya/Automobile_Sales_Analysis)
Modular Python ETL that turns **558k raw vehicle sales** into a validated, analysis-ready dataset with automated data-quality gates, then serves KPI SQL on DuckDB and Power BI analysis of sales trends, pricing and brand share.

`Python` `pandas` `ETL` `DuckDB` `Data Quality` `Power BI`

</td>
</tr>
<tr>
<td width="50%" valign="top">

### 🌐 [Web Traffic Analysis](https://github.com/kevalrakholiya/Web_Traffic_Analysis)
Raw session data modeled as a **star schema** (traffic fact with device, geography and source dimensions) behind a Power BI dashboard for session duration, bounce rate and channel performance. 21 report queries are tested against a DuckDB build.

`SQL` `DuckDB` `Star Schema` `Power BI` `CI`

</td>
<td width="50%" valign="top">

### 📉 [Customer Churn Data Mining](https://github.com/kevalrakholiya/Data-Mining_and_Machine_Learning_of_Customer_Churn_data)
Reproducible **CRISP-DM** churn pipeline comparing a decision-tree baseline against logistic regression, random forest and gradient boosting (**0.94 CV ROC-AUC**), with leakage tests. Plus: [BikeStore sales BI](https://github.com/kevalrakholiya/SQL_Excel_Tableau_BikeStore), with SQL reconciled to the Excel/Tableau dashboard.

`CRISP-DM` `scikit-learn` `Gradient Boosting` `CI`

</td>
</tr>
</table>

<br>

## 💼 Experience

| Role | Company | When | Focus |
|---|---|---|---|
| **Senior Data Analyst** | Century Group | Jul 2026 – now | 12+ ETL/ELT pipelines into Snowflake, layered data models, data quality framework, LLM document extraction, Power BI |
| **Sr. Associate, Marketing Analytics** | Genesis Motor America | Nov 2025 – Jun 2026 | Excel-to-Snowflake migration, star schemas, multi-source attribution (Adobe, GA4, CRM), Databricks |
| **Data Analyst** | Traffic Management Inc. | Dec 2023 – Oct 2025 | Informatica and NiFi ETL into Redshift and PostgreSQL, validation framework, RFM segmentation, Tableau |
| **Research Assistant, Data Analysis** | CSULB | Mar 2022 – Dec 2023 | Reproducible Python pipelines and statistical models on 10,000+ patient records; 3 publications supported |

<br>

## 🏅 Certifications & education

- **[AWS Certified Data Engineer – Associate](https://www.credly.com/badges/9be950cf-cfd2-4853-a1a2-b83f35f0fb2b/linked_in_profile)** · Amazon Web Services, 2025
- **[Google Advanced Data Analytics Professional Certificate](https://grow.google/certificates/)** · Google, 2024
- **[Google AI Essentials](https://www.coursera.org/account/accomplishments/verify/MPW69U4X74K5)** · Google, 2025
- **Business Analytics Certificate** · California State University, Long Beach, 2025
- **B.S. Management Information Systems** · California State University, Long Beach, 2021–2025

<br>

## 🏆 Hackathons

<details>
<summary><b>7 hackathons across California, 2024–2025</b> (click to expand)</summary>
<br>

| Event | What I built | Result |
|---|---|---|
| **UC Berkeley AI Hackathon 2024** | Automotive sales intelligence platform: SSIS ETL, star schema, Power BI, scikit-learn anomaly detection | 🥇 Best Data Engineering award |
| **HackDavis 2025** | RAG assistant for community health workers grounded in CDC and CDPH data (LangChain, OpenAI embeddings, ChromaDB) | Recognized in Social Good track |
| **SoCal Tech Week 2024** | Civic data platform: Reddit and X sentiment by LA neighborhood (spaCy, VADER, Streamlit) | Top 5 of 80+ teams, Social Impact |
| **TreeHacks 2025** | Real-time exercise recognition with MediaPipe Pose and an LSTM | 93% classification accuracy |
| **Hacktech 2025** | Heart disease risk model with SHAP explainability for clinicians | 0.91 AUC stacked ensemble |
| **LA Hacks 2025** | Player churn prediction benchmarking six classifiers with SMOTE | XGBoost +11% AUC over baselines |
| **DataHacks 2024** | Telecom churn prediction following CRISP-DM | 0.84 F1 on holdout |

</details>

<br>

## 🤝 Let's connect

I'm always happy to talk about **data platforms, LLM automation and analytics engineering**. The best way to reach me is [LinkedIn](https://www.linkedin.com/in/kevalrakholiya/) or [email](mailto:kevalrakholiya07@gmail.com).
