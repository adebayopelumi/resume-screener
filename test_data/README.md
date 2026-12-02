# ResumeInt Test Set: Machine Learning Engineer

A job description and 10 resumes for testing ResumeInt. Each resume tests something different. All people, companies and contact details are fictional: emails use `example.com` and phone numbers use the 555 fiction range.

## How to use it

1. Run the app (`streamlit run app.py`) and choose **Batch Ranking**.
2. Paste the contents of [`job_description.txt`](job_description.txt).
3. Upload all 10 files from [`resumes/`](resumes/).
4. Compare the ranking with the expected results below, then try the skill-weight slider at **0%**, **40%** (the default) and **70%**.

The job description names 29 skills from the built-in list. That count includes its "nice to have" skills.

## The resumes

| # | File | Format | Who they are | What it tests | A recruiter would rank them |
|---|---|---|---|---|---|
| 1 | `Adaeze_Nwosu_Resume.pdf` | PDF, classic | Senior ML engineer, 7 years, forecasting and recommendations | The ideal candidate: matches almost every requirement | **Top.** Clear first choice |
| 2 | `Hannah_Schmidt_Resume.pdf` | PDF, 2 pages | Maths teacher for 8 years, then 2 years as an ML engineer | **Chunking.** The ML experience starts after ~370 tokens of teaching history, past the model's 256-token limit | High, but below Adaeze (2 years of ML, the role asks for 3+) |
| 3 | `Lukas_Brandt_CV.docx` | Word, skills in a table | MLOps / platform engineer, 5 years | **Aliases** (`k8s`, `sklearn`, `HuggingFace`, `Golang`, `Google Cloud`) and **a Word table** | High-middle. Excellent on deployment, lighter on modelling |
| 4 | `Mei_Tanaka_Resume.pdf` | PDF, two columns | Data scientist, 4 years, statistics and A/B testing | **Two-column layout.** The sidebar text gets mixed into the main text when the PDF is read | Middle. Strong statistics, little production experience |
| 5 | `Samuel_Osei_Resume.txt` | Plain text | MSc graduate, projects and one internship | **Plain text** and a junior candidate | Middle-low. Promising, but below the 3 years asked for |
| 6 | `Isabela_Costa_Resume.pdf` | PDF, modern | Computer vision engineer, 6 years | Strong deep learning in a **neighbouring domain** (computer vision is only a "nice to have") | Middle-low |
| 7 | `Rahul_Mehta_CV.pdf` | PDF, classic | ML research scientist, PhD and postdoc | Deep ML knowledge, **no production experience** | Middle-low |
| 8 | `Grace_Mwangi_CV.docx` | Word, plain | Senior backend engineer, no ML | Shares the **DevOps skills** (Docker, Kubernetes, AWS, CI/CD) but has no ML | Low |
| 9 | `Kevin_Doyle_Resume.pdf` | PDF, modern | Sales account executive | **Keyword stuffing.** No ML experience, but a "Core Competencies" list with every buzzword in the job ad | Low. Should not be shortlisted |
| 10 | `Carlos_Mendoza_Resume.txt` | Plain text | Head chef | **Unrelated** resume, as a sanity check | Bottom |

## Results from a run on 2 December 2026

These results come from the app's own code, with the default skill weight of 40%.

| Rank | Resume | Match score | Semantic | Skills matched |
|---|---|---|---|---|
| 1 | Adaeze Nwosu | 69.1 | 69.2 | 20 / 29 |
| 2 | Hannah Schmidt | 69.1 | 66.9 | 21 / 29 |
| 3 | Kevin Doyle | 68.3 | 47.2 | 29 / 29 |
| 4 | Samuel Osei | 52.6 | 62.3 | 11 / 29 |
| 5 | Lukas Brandt | 51.6 | 53.8 | 14 / 29 |
| 6 | Mei Tanaka | 43.3 | 51.5 | 9 / 29 |
| 7 | Isabela Costa | 35.1 | 42.4 | 7 / 29 |
| 8 | Rahul Mehta | 31.2 | 40.5 | 5 / 29 |
| 9 | Grace Mwangi | 30.2 | 36.6 | 6 / 29 |
| 10 | Carlos Mendoza | 15.7 | 21.5 | 2 / 29 |

**What worked**

- The ideal candidate ranks first, and the unrelated chef ranks last.
- Every file was read: PDF, two-page PDF, two-column PDF, Word and plain text.
- Hannah's ML experience is found even though it starts deep in her resume, so chunking works.
- Lukas's aliases were recognised (`k8s` → kubernetes, `sklearn` → scikit-learn, `Google Cloud` → gcp).
- Mei's two-column PDF reads as mixed-up text, but her skills are still found.
- Lukas's skills table in Word is read. Before the fix the DOCX reader skipped tables, so he lost `pytorch`, `sql`, `machine learning` and `mentoring` and scored 46.0 with 10 / 29 skills.

**Weaknesses this test set exposes**

1. **Keyword stuffing pays off.** Kevin has no ML experience, yet he ranks 3rd at the default weight and 1st at a 70% skill weight (84.2, "strong"). His semantic score (47.2) is low, but listing all 29 skills outweighs it. At 0% skill weight he drops to 6th.
2. **Required and nice-to-have skills count the same.** The same goes for years of experience. Hannah (2 years of ML) ties with Adaeze (7 years). Samuel, a graduate, still ranks just above Lukas.
3. **Nobody counts as "strong".** Even the ideal candidate scores 69.1, just under the 70% threshold. With 29 skills in the job description, a full match is hard to reach.
