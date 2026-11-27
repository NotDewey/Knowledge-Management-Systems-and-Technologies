
# Nexo IT Knowledge Lab

An integrated Knowledge Management System developed for Nexo IT Services, a fictional IT support company.

The project brings document classification, recommendations, natural language queries, and knowledge graph visualization into a single platform to improve information retrieval and organizational knowledge reuse.

## Live Demo

[Access the prototype](https://notdewey.github.io/nexo-it-knowledge-lab/)

## Project Objective

Develop a functional knowledge management prototype that helps IT support analysts and new employees find relevant documents, reuse existing knowledge, and identify relationships between incidents, policies, and operational procedures.

## Features

### Automated Document Classification
Classifies new documents using TF-IDF and Logistic Regression into three categories:

- Policy/Process
- Support/Incidents
- Knowledge/Training

### Recommendation System
Recommends the five most relevant documents using TF-IDF and cosine similarity. Users can select an existing document or enter a free-text query.

### Knowledge Assistant
Answers natural language questions by retrieving relevant information from the document repository and providing references to the original sources.

### Knowledge Graph
An interactive visualization developed using NetworkX and SVG that connects:

- 30 documents
- 3 categories
- 27 concepts
- 149 relationships

### Document Library
A centralized repository containing 30 simulated IT support documents covering remote access, backups, security, onboarding, change management, and service operations.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Data processing and model development |
| Scikit-learn | Classification and TF-IDF |
| NumPy | Numerical operations |
| NetworkX | Knowledge graph generation |
| Matplotlib | Evaluation visualization |
| Flask | Local application and API |
| HTML, CSS, JavaScript | Web interface |
| JSON | Model and graph representation |
| GitHub Pages | Intended prototype hosting |

## System Architecture

The system uses a shared document corpus to support classification, recommendations, contextual answers, and knowledge graph exploration.

The Python implementation trains and exports the models, allowing the static web application to perform inference directly in the browser without requiring an external API or language model.

## Evaluation Results

### Recommendation System

| Metric | Result |
|---|---:|
| Precision@5 | 80% |
| Recall@5 | 80% |
| F1-score | 80% |

These results correspond to a specific retrieval scenario evaluated against manually assigned relevance labels.

### Document Classification

| Metric | Result |
|---|---:|
| Macro Precision | 22.2% |
| Macro Recall | 22.2% |
| Macro F1-score | 20.7% |
| Accuracy | 22.2% |

The classification model was evaluated using 21 training documents and 9 held-out documents. The results indicate that additional training data and human review are necessary before operational deployment.

## Installation

Clone the repository:

```bash
git clone https://github.com/NotDewey/nexo-it-knowledge-lab.git
cd nexo-it-knowledge-lab
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the environment on Windows:

```bash
.venv\Scripts\activate
```

Or on macOS/Linux:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Rebuild the models and evaluation evidence:

```bash
python build_evidence.py
```

Run the application:

```bash
python app.py
```

Open the following address in your browser:

http://127.0.0.1:8765

## Testing

Run the Python tests:

```bash
python -m unittest test_system -v
```

Verify browser and Python model consistency:

```bash
node test_browser_parity.mjs
```

## Project Resources

- Final Technical Report
- Executive Presentation
- Document Corpus
- Source Code
- Evaluation Metrics
- Execution Logs
- Screenshots and Test Evidence

## Expected Organizational Impact

The system aims to support:

- Faster information retrieval.
- Reuse of existing organizational knowledge.
- Internal employee training.
- Decision-making support.
- Reduced repetition of incident investigations.

These potential benefits require further validation through user testing.

## Limitations and Future Improvements

- Expand the labeled document corpus.
- Improve classification accuracy.
- Explore semantic embeddings for recommendations.
- Improve chatbot answer completeness.
- Conduct usability testing with users.
- Implement authentication and document-level access control.

## Author

Adriel Hinojosa

Software Development Engineering  
Universidad Tecmilenio

**Course:** Knowledge Management Systems and Technologies

## Disclaimer

Nexo IT Services is a fictional organization. All documents and operational scenarios were created for academic purposes. This system is an educational prototype and is not intended for production use.
