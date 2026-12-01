# ResumeInt — AI Resume Screener

![ResumeInt: an AI resume screener that ranks candidates against a job description](portfolio/page-images/page-01.png)

**An AI resume screener that compares every CV with your job description and ranks the best candidates in seconds.**

| | |
|---|---|
| **< 20 s** | to read and rank 100 PDF resumes on an Apple M2 Mac |
| **100% local** | Runs on your own computer. No paid AI APIs, no uploads to third parties. |
| **PDF · DOCX · TXT** | Screen one resume in detail, or rank a whole batch at once. |

📄 A 7-page visual overview of the project is in [`portfolio/ResumeInt-Portfolio.pdf`](portfolio/ResumeInt-Portfolio.pdf).

## The Problem

**Hundreds of CVs per role. Keyword filters miss good people.**

Reading every application by hand takes hours. Simple keyword filters are fast but brittle: they reject someone who writes "sklearn" instead of "scikit-learn", mistake everyday words like "go" for skills, and reward anyone who pastes in a list of buzzwords.

## The Solution

**Paste a job description, drop in the CVs, and get a ranked shortlist that shows its reasons.**

1. **Job description** — paste the role you are hiring for.
2. **Resumes** — upload one CV or a whole batch: PDF, DOCX or TXT.
3. **Scoring** — choose how much listed skills count versus overall fit.

![Job description, resume upload and skill weight slider](docs/screenshots/inputs.jpg)

## Features

- **Semantic matching** — understands meaning, not just keywords.
- **Skill-gap analysis** — matched and missing skills for every CV.
- **Batch ranking** — score and sort any number of resumes.
- **Adjustable scoring** — a slider balances skills against overall fit.
- **Visual reports** — charts, a leaderboard and a skills radar.
- **Private and local** — runs offline once the model is downloaded, with a native macOS desktop app.

## How It Works

**Two signals, one score.** Every resume is scored on two things: how closely its content matches the meaning of the job description, and how many of the required skills it lists. The two are blended into a single match score, and candidates are ranked by it.

```mermaid
flowchart LR
    IN["<b>Input</b><br/>Job description + resumes<br/>PDF · DOCX · TXT"] --> EX["<b>1 · Text extraction</b><br/>pdfplumber · python-docx"]

    subgraph A["A · Semantic similarity"]
        direction LR
        CH["<b>2A · Chunk</b><br/>128-token windows,<br/>32 tokens of overlap"] --> EM["<b>3A · Embed</b><br/>all-MiniLM-L6-v2<br/>384-dimension vectors"] --> CO["<b>4A · Coverage</b><br/>best resume chunk for<br/>each job chunk, averaged"]
    end

    subgraph B["B · Skill match"]
        direction LR
        SK["<b>2B · Detect skills</b><br/>122 skills in 5 categories<br/>+ aliases (k8s → kubernetes)"] --> CR["<b>3B · Context rules</b><br/>Go, R, Swift count only<br/>when written as a skill"] --> SM["<b>4B · Skill match</b><br/>skills found ÷<br/>skills the job asks for"]
    end

    EX --> CH
    EX --> SK
    CO --> MS["<b>Match score</b><br/>60% × semantic<br/>+ 40% × skills<br/>(weights set by slider)"]
    SM --> MS
    MS --> OUT["Ranked shortlist<br/>Skill gaps<br/>Charts & leaderboard"]
```

In detail:

1. **Text extraction.** pdfplumber and python-docx pull the text out of each file, and it is cleaned up.
2. **Semantic similarity.** Each document is split into overlapping 128-token chunks, and every chunk is embedded with the `all-MiniLM-L6-v2` sentence-transformer model. For each chunk of the job description, ResumeInt finds the most similar resume chunk (cosine similarity), then averages those best matches.
3. **Skill match.** Skills from the built-in list (`data/skills_db.py`) are found in the resume and the job description. The list understands alternative spellings (`sklearn` → `scikit-learn`, `k8s` → `kubernetes`) and plurals. Words that are also everyday English (`Go`, `R`, `Swift`, `RAG`) only count when written like a skill, for example `Python, Go` or `experience in R`. Skill match = matched skills ÷ skills in the job description.
4. **Match score** = `(100 − w)%` × semantic similarity + `w%` × skill match, where `w` is the skill-weight slider (default 40%). If the job description contains none of the known skills, the match score is the semantic similarity alone.
5. **Ranking.** Candidates are sorted by match score. 70% or more counts as a strong match, 45–70% as a potential match, and under 45% as weak. These thresholds are rules of thumb, not calibrated values.

## Single Resume Analysis

**See exactly why a candidate scores the way they do.**

![Analysis results for one resume: verdict, metrics and missing skills](docs/screenshots/single-analysis.jpg)

1. **Verdict** — strong, potential or weak match, with both scores behind it.
2. **Headline metrics** — match score, semantic similarity, skill match and skills matched.
3. **Skill gap** — the required skills the candidate has and the ones they don't mention (here, 10 are missing).
4. **Category radar** — resume vs. job description across five skill areas.

![Skill category radar chart](docs/screenshots/category-radar.jpg)

Every number can be traced back to the resume, so the result is easy to explain to a hiring manager. For the candidate above:

```text
  0.6 × 53.1%  semantic similarity
+ 0.4 × 54.5%  skill match
= 53.7%        potential match
```

## Batch Ranking

**Rank a whole pile of CVs in one go.** Upload any number of resumes. ResumeInt scores each one, sorts them, and color-codes the shortlist: 🟩 strong (70%+), 🟧 potential (45–70%), 🟥 weak (under 45%). Moving the skill-weight slider re-ranks everyone instantly, because the embeddings are cached.

![Match score bar chart for six candidates](docs/screenshots/batch-chart.jpg)

![Candidate leaderboard with semantic and skill scores](docs/screenshots/leaderboard.jpg)

> The screenshots show fictional sample CVs scored against a sample Machine Learning Engineer job description.

## Under the Hood

### Reads the whole resume

The embedding model reads at most 256 tokens of any input and silently drops the rest, so a naive version would ignore most of a long CV. ResumeInt splits every document into overlapping 128-token chunks and matches each part of the job description with the best part of the resume. All chunks from all resumes are embedded in one batched call, so screening 100 CVs takes one pass of the model.

**Result:** every section of every CV counts toward the score, not just the opening summary.

### Skill matching that knows tech

Tech-aware word boundaries, aliases and context rules. Real output from the matcher:

| Text | Skills found |
|---|---|
| "Built services in C++ and C#, trained models with sklearn." | `c#` `c++` `scikit-learn` |
| "Deployed to k8s on Google Cloud; dashboards in PowerBI." | `gcp` `kubernetes` `power bi` |
| "Languages: Python, Go, R" | `go` `python` `r` |
| "Happy to go to the R&D meeting and give a swift reply." | none: everyday words are ignored |
| "Designed RAG pipelines with LLMs and vector databases." | `llm` `rag` `vector database` |

### Fast, private, adjustable

Measured on an Apple M2 Mac with the app's own code:

| | |
|---|---|
| **1–2 s** | to score and rank 100 resumes once their text has been extracted |
| **< 20 s** | end to end for 100 PDF resumes, including reading the files |
| **22M** | parameter model that runs locally on CPU or Apple GPU, with no API costs |
| **0–100%** | skill-weight slider; results are cached, so re-ranking is instant |

## Tech Stack

| Technology | Role |
|---|---|
| Python 3.10+ | Core language |
| Sentence-Transformers | `all-MiniLM-L6-v2` embeddings |
| PyTorch | Model runtime, CPU or Apple GPU |
| NumPy | Vectorized cosine similarity |
| Streamlit | Web interface |
| Plotly | Interactive charts |
| pdfplumber · python-docx | PDF and Word parsing |
| PyWebView | Native macOS desktop app |

## What This Project Demonstrates

- **Applied NLP** — transformer embeddings and semantic similarity.
- **Explainable scoring** — every score breaks down into parts a recruiter understands.
- **Usable product** — a clean interface and desktop app for non-technical users.
- **Careful engineering** — edge cases like C++, C#, "Go" and long documents handled and tested.

## Project Structure

```text
resume-screener/
├── app.py                 # Main Streamlit application
├── desktop.py             # Native macOS desktop launcher
├── build_app.py           # Builds the ResumeInt.app bundle
├── generate_icon.py       # Generates the macOS application icon
├── ResumeInt.icns         # macOS application icon
├── requirements.txt       # Python dependencies
├── setup.sh               # Conda setup script
├── data/
│   └── skills_db.py       # Skill categories, aliases and context rules
├── src/
│   ├── pdf_parser.py      # PDF, DOCX, and TXT text extraction
│   ├── skill_extractor.py # Skill extraction and overlap analysis
│   ├── embeddings.py      # Chunked embeddings and semantic similarity
│   └── scoring.py         # Match score (similarity + skills) and ranking
├── docs/
│   └── screenshots/       # Screenshots used in this README
└── portfolio/
    ├── ResumeInt-Portfolio.pdf  # 7-page visual overview of the project
    └── page-images/             # Each PDF page as a PNG
```

## Installation

### Option 1: Use the setup script

Make sure Conda is installed, then run:

```bash
chmod +x setup.sh
./setup.sh
```

Activate the environment if needed:

```bash
conda activate resume-screener
```

### Option 2: Install manually

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

On Windows:

```powershell
.venv\Scripts\activate
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

## Run the Web App

```bash
streamlit run app.py
```

Streamlit will open the application in your browser. By default, it is usually available at:

```text
http://localhost:8501
```

## Using ResumeInt

### Single Resume Mode

1. Select **Single Resume**.
2. Paste the job description.
3. Upload a PDF, DOCX, or TXT resume.
4. Review:
   - match score
   - semantic similarity score
   - skill-match percentage
   - matched skills
   - missing skills
   - category coverage
   - extracted resume text

### Batch Ranking Mode

1. Select **Batch Ranking**.
2. Paste the job description.
3. Upload multiple resumes.
4. Review:
   - ranked candidates
   - match, semantic and skill scores
   - average match score
   - number of strong matches
   - top-candidate skill breakdown

## Optional: Run as a macOS Desktop App

The desktop wrapper uses PyWebView to launch Streamlit inside a native macOS window.

Install the additional desktop dependency:

```bash
pip install pywebview
```

Run the desktop launcher:

```bash
python desktop.py
```

The desktop app starts Streamlit on port `8502` and opens it in a native Cocoa window.

## Build the macOS App Bundle

The included build script creates `ResumeInt.app` inside `~/Applications`.

Before running it, check the paths near the top of `build_app.py` and update them for your machine:

```python
PROJ = os.path.expanduser("~/resume-screener")
PYTHON = os.path.expanduser("~/miniconda3/envs/resume-screener/bin/python")
```

Then run:

```bash
python build_app.py
```

To generate the `.icns` icon first, install Pillow and run:

```bash
pip install pillow
python generate_icon.py
```

> Note: `generate_icon.py` currently contains a machine-specific output path. Update the `out` variable before running it on another computer.

## Notes

- The first run downloads the sentence-transformer model (about 90 MB). After that, ResumeInt works offline.
- Resume quality, formatting, and the wording of the job description can affect match scores.
- Similarity scores should support human review, not replace it. Hiring decisions should consider experience, achievements, context, and fair evaluation practices.
- The current `requirements.txt` covers the main Streamlit application. Install `pywebview` for desktop mode and `Pillow` for icon generation.

## Future Improvements

- Export reports as CSV or PDF
- Support custom skill dictionaries
- Add resume anonymization
- Improve explainability for similarity scores
- Add Docker support
- Add automated tests and CI

## Need Something Like This?

I build AI tools like this one:

- Resume screening, candidate matching and job-matching tools
- Semantic search over documents, products or support tickets
- NLP pipelines: text extraction, entity and skill extraction, classification
- Dashboards and internal tools that put ML models in front of real users
- Private AI that runs locally for sensitive data

Tell me about the workflow that eats your team's time, and I'll show you how I'd automate it. You can reach me through my GitHub profile, [adebayopelumi](https://github.com/adebayopelumi).

## Contributing

Contributions are welcome. Fork the repository, create a feature branch, make your changes, and open a pull request.

```bash
git checkout -b feature/your-feature-name
git commit -m "Add your feature"
git push origin feature/your-feature-name
```

## License

This project is licensed under the [MIT License](LICENSE).

---

<p align="center">Built with Python, NLP, and Streamlit.</p>
