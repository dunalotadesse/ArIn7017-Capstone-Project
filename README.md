# Amharic-Based Public Health Information Chatbot

## 1. Project Overview

This project develops an Amharic-language, retrieval-based chatbot for providing source-grounded public health information in three domains:

- Malaria
- Nutrition
- Maternal health

The system uses a curated Amharic FAQ knowledge base, machine-learning-based intent classification, and hybrid information retrieval combining BM25 lexical retrieval with multilingual E5 semantic embeddings to identify relevant health information.

The chatbot is designed for general health education. It is not intended to diagnose medical conditions, prescribe medication, or replace professional healthcare services.

## 2. Project Objectives

- Develop and curate an Amharic public-health FAQ knowledge base.
- Implement and compare different information retrieval approaches.
- Develop an intent classification model for health-related queries.
- Implement semantic retrieval using multilingual sentence embeddings.
- Integrate retrieval and classification into a chatbot application.
- Implement safety controls, source traceability, and answer abstention.
- Evaluate the chatbot using a constructed query dataset, retrieval metrics, classification metrics, and automated software tests.
- Evaluate retrieval performance, classification performance, and application safety.

## 3. Technologies and Tools

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Pandas and NumPy | Data processing |
| Scikit-learn | Machine learning and classification |
| BM25 | Lexical information retrieval |
| Sentence Transformers | Semantic retrieval |
| Multilingual E5-small | Text embeddings |
| PyTorch | Deep learning framework |
| Joblib | Model serialization |
| Streamlit | Chatbot interface |
| Pytest | Automated testing |
| Jupyter Notebook | Experimentation and development |
| Git and GitHub | Version control |

## 4. System Architecture

The chatbot follows a retrieval-based architecture.

1. The user submits a question in Amharic.
2. The intent classification component identifies the predicted query category.
3. BM25 performs lexical retrieval, while the multilingual E5 model generates semantic embeddings and retrieves relevant FAQ records.
4. Reciprocal Rank Fusion (RRF) combines the lexical and semantic retrieval rankings.
5. Retrieval similarity and category consistency are evaluated.
6. FAQ approval status and answer availability are verified.
7. Source mappings and source approval status are checked.
8. Risk level and safety conditions are evaluated.
9. The chatbot provides an approved answer, escalates the query, or abstains when the required conditions are not satisfied.

The architecture incorporates safety gates to reduce the risk of displaying unapproved, unsupported, or inappropriate health information.

## 5. Knowledge Base and Data Sources

The chatbot uses a curated Amharic public-health FAQ knowledge base containing 120 records across three health domains.

| Domain | FAQ records |
|---|---:|
| Malaria | 40 |
| Nutrition | 40 |
| Maternal health | 40 |
| **Total** | **120** |

Each FAQ record contains:

- FAQ identifier
- Health category
- Amharic question
- Amharic answer
- Source identifier
- Risk level
- Review status

A source register and FAQ-to-source mapping files support source traceability and verification of the information associated with individual FAQ records.

### Evaluation dataset

A separate evaluation dataset contains 1,080 unique queries:

| Query category | Number |
|---|---:|
| In-scope queries | 960 |
| Out-of-scope queries | 120 |
| **Total** | **1,080** |

A separate evaluation dataset contains 1,080 constructed queries: 960 in-scope queries and 120 out-of-scope queries. The in-scope queries are distributed equally across the three health domains, with 320 queries per domain. The dataset contains 120 unique in-scope query groups, each represented by eight paraphrases. Five-fold evaluation was conducted using group-based splitting to prevent paraphrases from the same group appearing across different folds.

## 6. Machine Learning and Retrieval Evaluation

### Retrieval model comparison

Four retrieval approaches were evaluated:

| Metric | TF-IDF | BM25 | E5 | Hybrid |
|---|---:|---:|---:|---:|
| Recall@1 | 37.08% | 38.12% | **47.81%** | 45.73% |
| Recall@3 | 57.92% | 58.13% | **74.79%** | 70.52% |
| Recall@10 | 75.52% | 75.73% | **88.54%** | 86.88% |
| MRR@10 | 49.61% | 50.43% | **62.21%** | 59.91% |
| nDCG@5 | 52.66% | 53.66% | **65.94%** | 63.32% |

In the initial retrieval model comparison, multilingual E5 achieved the strongest overall performance across the reported retrieval metrics. The final chatbot implementation uses a hybrid retrieval approach combining BM25 and E5 through Reciprocal Rank Fusion (RRF). The choice of the final architecture should not be interpreted as evidence that the hybrid approach outperformed standalone E5 in the initial comparison.

Following revisions to two FAQ questions (NUT012 and MAT008), the final retrieval release was evaluated against the previous release.

|Metric	| Before (%)	| After (%)	|
|---:|---:|---:|
|Recall@1	| 49.792	| 50.208	|
|Recall@3	| 75.000	| 75.208	|
|Recall@10	| 88.958	| 89.375	|
|MRR@10	| 63.525	| 63.867	|
|nDCG@5	| 67.425	| 67.683	|

The revisions produced small improvements across all reported metrics. These results represent a release comparison.

### Intent classification

The combined word-level and character-level TF-IDF features with Logistic Regression achieved:

- Accuracy: 85.19%
- Macro precision: 85.35%
- Macro recall: 86.20%
- Macro F1-score: 85.71%

These classification metrics were obtained through five-fold evaluation. The final classifier was subsequently trained on the complete query dataset.

### Evaluation limitations

- Retrieval evaluation used the complete 120-FAQ knowledge base.
- The reported E5 similarity threshold of 0.875 is provisional and is not a calibrated probability.
- The threshold was evaluated on the same dataset used for its selection.
- The multilingual E5 model was pretrained and used to generate embeddings; it was not fine-tuned on the project-specific Amharic public-health dataset.
- Retrieval performance may vary with Amharic dialects, spelling variations, code-switching, unseen queries, and changes to the FAQ knowledge base.

## 7. Application Installation and Execution

### Requirements

Python and the dependencies listed in `requirements.txt` are required.

### Installation

Clone or download the project repository and navigate to its root directory.

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it in Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

### Run the chatbot

From the project root directory:

```bash
python -m streamlit run app/streamlit_app.py
```

The Streamlit application provides an Amharic-language chat interface.

## 8. Automated Testing

The project includes automated tests for the chatbot engine.

Run the tests from the project root:

```bash
python -m pytest tests/test_chatbot_engine.py -v
```

### Current test results

| Test indicator | Result |
|---|---:|
| Total tests | 12 |
| Passed | 12 |
| Failed | 0 |
| Pass rate | 100% |

The tests cover:

- Empty query handling
- Out-of-scope rejection
- Retrieval failure
- Low similarity rejection
- Category mismatch
- FAQ approval validation
- High-risk escalation
- Missing source mapping
- Unregistered sources
- Unapproved sources
- Missing answers
- Successful passage through all safety gates

Automated tests evaluate the implemented software logic and safety-control behavior using predefined test cases. They do not establish the clinical correctness, completeness, or effectiveness of the chatbot's responses.

## 9. Medical Safety and Ethical Considerations

The chatbot is designed as a public-health information prototype.

Its safety principles include:

- No diagnosis or personalized prescriptions.
- Rejection of out-of-scope queries.
- Abstention when retrieval confidence is insufficient.
- No display of unapproved FAQ answers.
- Source approval and traceability checks.
- Escalation of approved high-risk content to professional care.
- Recognition of the importance of Amharic language variation and health literacy.

### Clinical approval status

**Clinical approval is pending.**

The current application must remain a development and research prototype. Successful software tests do not authorize public clinical deployment.

## 10. Project Structure

```text
Amharic_Health_Chatbot/
│
├── app/
│   └── streamlit_app.py
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── external/
│
├── docs/
│
├── models/
│   ├── amharic_intent_classifier.joblib
│   └── e5_retrieval/
│       ├── faq_embeddings.npy
│       ├── faq_metadata.csv
│       └── retrieval_config.json
│
├── notebooks/
│
├── results/
│   ├── chatbot_safety_test_results.csv
│   ├── automated_test_coverage_report.csv
│   └── project_status_report.csv
│
├── src/
│   ├── chatbot/
│   │   └── chatbot_engine.py
│   ├── classification/
│   │   └── intent_classifier.py
│   └── retrieval/
│       └── e5_retriever.py
│
├── tests/
│   └── test_chatbot_engine.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

## 11. Current Project Status

| Component | Status |
|---|---|
| FAQ knowledge base | Created |
| Source traceability | Audited |
| Intent classifier | Implemented |
| Retrieval models | Evaluated |
| E5 retrieval module | Implemented |
| Chatbot engine | Implemented |
| Streamlit interface | Implemented |
| Safety controls | Implemented |
| Automated tests | 12/12 passed |
| Dependency validation | Passed |
| Clinical approval | Pending |
| Public deployment | Not approved |

## 12. Conclusion

This project demonstrates the development of an Amharic-based hybrid retrieval chatbot for public health information, integrating intent classification, BM25 lexical retrieval, multilingual E5 semantic embeddings, Reciprocal Rank Fusion, source traceability, and safety controls.

Four retrieval approaches were evaluated, with the multilingual E5 model achieving the strongest performance in the initial comparison. The final production release demonstrated modest improvements across the five reported retrieval metrics following two validated FAQ question revisions.

The project also incorporates automated software testing and safety validation. However, retrieval performance and successful software testing do not establish clinical effectiveness or medical safety.

Further work is required in independent clinical review, FAQ quality assurance, external evaluation, and assessment of Amharic dialect and spelling variations. Public clinical deployment should remain conditional on appropriate clinical approval and governance.

---

**Project type:** Natural Language Processing  Project

**Primary language:** Amharic

**Application type:** Retrieval-based public-health chatbot
