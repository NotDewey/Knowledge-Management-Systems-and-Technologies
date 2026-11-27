# Nexo IT Knowledge Lab

An integrated academic prototype for a **fictional IT support organization**. All 30 English documents are original simulated material. The system integrates document classification, Top-5 recommendations, a retrieval-grounded chatbot, and a knowledge graph. It runs without API keys.

## Quick start

Use Python 3.12 (tested version: 3.12.14).

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python app.py
```

Open **http://127.0.0.1:8765**. The complete frozen browser model is included, so no rebuild is needed for first use. On macOS/Linux, activate with `source .venv/bin/activate`. `requirements-lock.txt` lists the exact top-level versions used to generate the evidence.

## Components and file structure

```text
corpus.csv                 30 documents with unique id, title and text
recommender.py             Activity 3: TF-IDF and cosine similarity
evaluate.py                Activity 4: labels, metrics and plots
chatbot.py                 Activity 5: grounded extractive answers
classifier.py              Logistic regression and holdout evaluation
graph.py                   NetworkX ontology and similarity links
app.py                     Flask UI and Python JSON endpoints
build_evidence.py          Reproduce tests, metrics and browser model
build_corpus.py            Recreate the original fictional corpus
requirements.txt          Compatible runtime dependencies
requirements-lock.txt     Exact tested top-level versions
test_system.py             Behavioral tests
test_browser_parity.mjs    Browser/Python computational parity checks
evidencias/                Real logs, labels, splits, plots and screenshots
site/dist/                 Portable browser application and frozen model
```

## Activity 3: document recommendations

```powershell
python recommender.py --id DOC002
python recommender.py --id DOC008
python recommender.py --query "restore deleted customer files after a failed backup"
python recommender.py --query "VPN connection fails after password change" --json
```

Both ID and free-text modes return five unique documents with cosine scores. ID queries exclude the seed. Lowercasing, accent normalization, special-character replacement and a fixed English stopword list precede unigram/bigram TF-IDF. Term frequencies are sublinear and vectors are L2-normalized. This is **lexical similarity**, not pretrained semantic embeddings. Missing files, malformed CSV rows, duplicate IDs, unknown IDs and empty queries raise readable errors. An out-of-vocabulary query returns zero scores and should be rephrased.

## Activity 4: unchanged baseline evaluation

```powershell
python evaluate.py
```

The query is `VPN connection fails after password change`. Relevant documents must contain a corrective action or an applicable policy for that specific failure. Ground truth includes DOC001, DOC002, DOC003, DOC004 and DOC026. Labels are defined by operational content, not by the returned ranking. `evidencias/activity4/validation.csv` contains all 30 labels, predictions, outcomes and reasons.

Actual counts: **TP=4, FP=1, FN=1, TN=24**. Precision@5, recall@5 and F1@5 are all **0.800**. The false positive is DOC005 (training without recovery steps); the false negative is DOC026 (alternate terminology). One author labeled this deliberately synonym-sensitive scenario. It is not an independently validated general performance estimate. The original recommender is not modified to improve this Activity 4 result.

## Activity 5: natural language chatbot

Open Knowledge assistant and try:

1. `What is DOC006 about?` (general information)
2. `What documents are related to DOC002?` (recommendation)
3. `How do I restore deleted customer files after a failed backup?` (free-form)
4. `What is the weather on Jupiter tomorrow?` (out-of-domain control)

The chatbot retrieves context and generates a deterministic extractive response with source citations. It has **no pretrained generative LLM** and no conversational memory. Direct-ID answers return two source sentences. Free-form questions retrieve up to three documents and select two sentences per document by term overlap. Scores below 0.10 trigger abstention when no document ID is given. This heuristic is not calibrated confidence. The restoration answer omits the later checksum-validation sentence, a documented limitation.

## Classification and graph

Classification uses TF-IDF and logistic regression (`C=4`, `random_state=42`). An isolated stratified evaluation fits its vectorizer only on 21 training documents and tests nine held-out documents. Macro precision=0.222, macro recall=0.222, macro F1=0.207 and accuracy=0.222. These weak results require human review. The deployed classifier then refits on all 30 documents. Its uncalibrated probabilities are not holdout performance.

The graph contains **60 nodes and 149 edges**: 30 documents, three categories, and 27 concepts. Curated relationships are `belongs_to`, `mentions`, and `related_concept`. Document `lexically_similar` edges connect each document's top two neighbors where cosine is at least 0.10. The graph is undirected. Select a focus document or a node to inspect labeled relationships and open the source record.

## Reproduce the evidence

```powershell
python build_evidence.py
python -m unittest test_system -v
node test_browser_parity.mjs
```

The Node parity check requires an ordinary recent Node.js installation; Node is not needed to run the Python app. Eleven behavioral tests passed. The parity script checks three recommendation executions, four chatbot cases, the evaluation ranking and classifier probability normalization. Browser screenshots show actual interaction with the running system. Model numbers are computed rather than decorative examples.

## Hosted deployment and repository

Prototype: https://nexo-it-knowledge-lab-oct26.lushcorgi132.chatgpt.site

Source repository equivalent: https://nexo-it-knowledge-lab-oct26.lushcorgi132.chatgpt.site/downloads/nexo-source.zip

Reflection video: https://nexo-it-knowledge-lab-oct26.lushcorgi132.chatgpt.site/downloads/Activity3_Reflection.mp4

The owner approved public access for course review. Anyone with the prototype link can view the fictional corpus and download the project resources. A downloadable source ZIP and a Git bundle are provided; no public GitHub repository is claimed. To open the bundle as a local Git repository, run `git clone Nexo_Source.bundle nexo-knowledge-lab`.

The static hosted runtime uses the same fitted vocabulary, IDF weights, sparse vectors and classifier coefficients exported by Python. It needs no server or external CDN. The local Flask JSON endpoints are `/api/recommend`, `/api/chat`, `/api/classify` (POST) and `/api/graph` (GET). The Flask development server is not a production deployment configuration.

## Limitations and next iteration

The corpus is small and simulated. Synonyms and ambiguous wording affect lexical retrieval. Extracted answers can omit mandatory steps. There is no document-level authorization, persistent live editing, external integrations or production outcome study. All corpus data is accessible to a visitor who has site access. Confidential documents would require server-side authorization and a controlled publishing pipeline. Improve independently labeled data, test controlled synonyms or semantic retrieval, add document-purpose metadata, return complete procedures, and run a timed pilot with users.

## Sources

AI tools assisted drafting and development. The reflection video uses Microsoft Zira synthetic English narration.

- scikit-learn: [TfidfVectorizer](https://scikit-learn.org/stable/modules/generated/sklearn.feature_extraction.text.TfidfVectorizer.html)
- scikit-learn: [Precision, recall and F-score](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.precision_recall_fscore_support.html)
- scikit-learn: [LogisticRegression](https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.LogisticRegression.html)

Course task links:

- Activity 3: https://cursos.tecmilenio.mx/courses/250962/assignments/4531798
- Activity 4: https://cursos.tecmilenio.mx/courses/250962/assignments/4531802
- Activity 5: https://cursos.tecmilenio.mx/courses/250962/assignments/4531807
- Final project: https://cursos.tecmilenio.mx/courses/250962/assignments/4531812
