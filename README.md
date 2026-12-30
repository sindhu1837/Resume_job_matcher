# 🎯 Resume Job Matcher

A Python-based web application that helps job seekers analyse their resumes and compare their skills with job descriptions.

The application identifies matching skills, missing skills, and additional skills, providing a resume match score to help users understand their compatibility with a job opportunity.

## 🚀 Features

- **Resume Upload:** Upload resumes in PDF or TXT format.
- **Resume Analysis:** Extract and identify skills from resume content.
- **Job Description Matching:** Compare resume skills against job requirements.
- **Match Score:** Calculate a percentage-based skill match score.
- **Skill Gap Analysis:** Identify matched, missing, and additional skills.
- **Visual Analytics:** Display skill analysis through charts.
- **Downloadable Report:** Download the analysis results.
- **Interactive Dashboard:** View match statistics and navigate between application pages.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application framework |
| Pandas | Data processing |
| PyPDF | PDF text extraction |
| Regular Expressions | Skill identification and matching |

## 📂 Project Structure

```text
Resume_job_matcher/
│
├── .streamlit/
│   └── config.toml
│
├── app.py
├── skills.txt
├── requirements.txt
├── README.md
└── screenshot.png
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/sindhu1837/Resume_job_matcher.git
```

### 2. Navigate to the project directory

```bash
cd Resume_job_matcher
```

### 3. Install dependencies

```bash
py -m pip install -r requirements.txt
```

### 4. Run the application

```bash
py -m streamlit run app.py
```

### 5. Open the application

Streamlit will provide a local URL, usually:

```text
http://localhost:8501
```

Open it in your browser.

## 📖 How to Use

1. Open the Resume Matcher application.
2. Navigate to the Resume Matcher page.
3. Upload your resume in PDF/TXT format or paste its content.
4. Paste the target job description.
5. Click **Analyse Resume**.
6. View your match score and skill analysis.
7. Download your analysis report.

## 🧠 How It Works

The application follows a keyword-based skill-matching approach:

1. Extracts text from the uploaded resume.
2. Identifies recognised skills using a predefined skill dictionary.
3. Extracts skills from the job description.
4. Compares both skill lists.
5. Calculates the match percentage.

**Match Score Formula:**

```text
Match Score = (Matched Skills / Job Skills) × 100
```

The score represents skill overlap, not an overall assessment of a candidate's suitability.

## 🔮 Future Improvements

- Improve skill extraction accuracy.
- Implement semantic similarity using NLP.
- Generate detailed PDF reports.
- Provide personalised skill recommendations.
- Integrate machine learning-based resume analysis.

## 🌐 Live Demo

[Open Resume Job Matcher](https://resumejobmatcher-nxevphywmsjtuccjhffpxi.streamlit.app/)

## 👩‍💻 Author

Developed as a Python-based project to explore resume analysis, skill extraction, and job matching.

---

⭐ If you find this project useful, consider giving the repository a star!