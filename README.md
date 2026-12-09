# Amharic-Based Public Health Information Chatbot

## 1. Project Overview

This project develops an Amharic-language, retrieval-based chatbot for providing source-grounded public health information in three domains:

- Malaria
- Nutrition
- Maternal health

The system uses a curated Amharic FAQ knowledge base, machine-learning-based intent classification, and semantic information retrieval to identify relevant health information.

The chatbot is designed for general health education. It is not intended to diagnose medical conditions, prescribe medication, or replace professional healthcare services.

## 2. Project Objectives

- Develop and curate an Amharic public-health FAQ knowledge base.
- Implement and compare different information retrieval approaches.
- Develop an intent classification model for health-related queries.
- Implement semantic retrieval using multilingual sentence embeddings.
- Integrate retrieval and classification into a chatbot application.
- Implement safety controls, source traceability, and answer abstention.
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

1. User submits an Amharic question.
2. The intent classifier identifies the predicted category.
3. The E5 retrieval model retrieves relevant FAQ records.
4. Similarity and category consistency are checked.
5. FAQ approval status is verified.
6. Source mappings and source approval are checked.
7. Risk level and answer availability are evaluated.
8. The system provides an answer, escalates, or abstains.

The system includes safety gates to prevent unapproved FAQ answers and unsupported information from being displayed.

## 5. Knowledge Base and Data Sources

The master FAQ dataset contains 120 records:

| Domain | FAQ records |
|---|---:|
| Malaria | 40 |
| Nutrition | 40 |
| Maternal health | 40 |
| **Total** | **120** |

Each FAQ includes:

- FAQ identifier
- Health category
- Amharic question
- Amharic answer
- Source identifier
- Risk level
- Review status

A source register and FAQ-to-source mapping files support source traceability.

Original FAQ records are preserved. Proposed revisions are maintained separately for review.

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

The multilingual E5 model achieved the strongest overall retrieval performance.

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
- Independent external clinical validation has not been completed.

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

These results demonstrate software-level test success, not clinical accuracy or medical safety certification.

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

All 120 FAQ records currently have pending review status. High-priority clinical reviews also remain pending.

The source register contains candidate sources that have not received clinical approval.

Consequently, the current application must remain a development and research prototype. Successful software tests do not authorize public clinical deployment.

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

This project demonstrates the development of an Amharic retrieval-based public-health chatbot integrating intent classification, multilingual semantic retrieval, source traceability, and safety controls.

The multilingual E5 model achieved the best retrieval results among the evaluated approaches.

Further work is required in clinical review, FAQ quality assurance, independent evaluation, and validation across Amharic language variations before the system can be considered for public deployment.

---

**Project type:** MSc Artificial Intelligence / Natural Language Processing Research Project

**Primary language:** Amharic

**Application type:** Retrieval-based public-health chatbot