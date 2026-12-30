
import re
import pandas as pd
import streamlit as st
from pypdf import PdfReader

# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="Resume Matcher",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ==================================================
# SESSION STATE
# ==================================================

if "result" not in st.session_state:
    st.session_state.result = None

if "total_checks" not in st.session_state:
    st.session_state.total_checks = 0

# ==================================================
# PAGE ROUTING
# ==================================================

page = st.query_params.get("page", "home")

if page not in ["home", "matcher", "about"]:
    page = "home"

# ==================================================
# CUSTOM CSS
# ==================================================

st.markdown("""
<style>

.stApp {
    background: #F5F7FB;
    color: #1E293B;
}

#MainMenu, footer {
    visibility: hidden;
}

.block-container {
    max-width: 1200px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* Navigation */

.navbar {
    background: white;
    border: 1px solid #E2E8F0;
    border-radius: 14px;
    padding: 20px 28px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 42px;
    box-shadow: 0 4px 15px rgba(15,23,42,0.04);
}

.brand {
    color: #2563EB !important;
    font-size: 25px;
    font-weight: 800;
    text-decoration: none !important;
}

.nav-links {
    display: flex;
    gap: 30px;
    align-items: center;
}

.nav-links a {
    color: #475569 !important;
    font-size: 17px;
    font-weight: 650;
    text-decoration: none !important;
    padding: 9px 3px;
}

.nav-links a:hover,
.nav-links a.active {
    color: #2563EB !important;
}

/* Headings */

.main-heading {
    font-size: 40px;
    font-weight: 800;
    color: #0F172A;
    margin-bottom: 10px;
}

.sub-heading {
    font-size: 17px;
    color: #64748B;
    line-height: 1.7;
    margin-bottom: 30px;
}

.section-heading {
    font-size: 25px;
    font-weight: 750;
    color: #0F172A;
    margin-top: 30px;
    margin-bottom: 18px;
}

/* Dashboard cards */

.metric-card {
    background: white;
    border: 1px solid #E2E8F0;
    border-radius: 14px;
    padding: 22px;
    min-height: 125px;
    box-shadow: 0 3px 12px rgba(15,23,42,0.04);
}

.metric-label {
    font-size: 15px;
    color: #64748B;
    font-weight: 600;
}

.metric-value {
    font-size: 30px;
    font-weight: 800;
    color: #2563EB;
    margin-top: 10px;
}

/* Feature cards */

.info-card {
    background: white;
    padding: 25px;
    border: 1px solid #E2E8F0;
    border-radius: 14px;
    min-height: 175px;
    box-shadow: 0 3px 12px rgba(15,23,42,0.04);
}

.info-card h3 {
    color: #2563EB;
    font-size: 20px;
    margin-bottom: 12px;
}

.info-card p {
    color: #64748B;
    font-size: 15px;
    line-height: 1.7;
}

/* Highlight section */

.hero-card {
    background: #EFF6FF;
    border: 1px solid #DBEAFE;
    border-radius: 16px;
    padding: 28px;
    margin-top: 25px;
}

.hero-card h3 {
    color: #1D4ED8;
    font-size: 23px;
}

.hero-card p {
    color: #475569;
    font-size: 16px;
}

/* Buttons */

.stButton button,
.stDownloadButton button,
.stLinkButton a {
    background: #2563EB;
    color: white !important;
    border: none;
    border-radius: 9px;
    font-weight: 650;
    padding: 10px 18px;
}

.stButton button:hover,
.stDownloadButton button:hover,
.stLinkButton a:hover {
    background: #1D4ED8;
}

/* Input labels */

label {
    font-weight: 600 !important;
}

/* Footer */

.custom-footer {
    text-align: center;
    color: #94A3B8;
    font-size: 14px;
    padding: 30px 0 10px;
    border-top: 1px solid #E2E8F0;
    margin-top: 50px;
}

/* Mobile */

@media (max-width: 700px) {
    .navbar {
        flex-direction: column;
        gap: 18px;
        padding: 18px;
    }

    .nav-links {
        gap: 15px;
        flex-wrap: wrap;
        justify-content: center;
    }

    .main-heading {
        font-size: 30px;
    }
}

</style>
""", unsafe_allow_html=True)

# ==================================================
# NAVIGATION
# ==================================================

def navigation(current_page):

    links = [
        ("home", "Home"),
        ("matcher", "Resume Matcher"),
        ("about", "About")
    ]

    nav_links = ""

    for page_name, label in links:
        active_class = (
            "active" if current_page == page_name else ""
        )

        nav_links += f"""
        <a class="{active_class}" href="?page={page_name}">
            {label}
        </a>
        """

    nav_html = f"""
    <div class="navbar">
        <a class="brand" href="?page=home">
            🎯 Resume Matcher
        </a>

        <div class="nav-links">
            {nav_links}
        </div>
    </div>
    """

    st.html(nav_html)


navigation(page)

# ==================================================
# SKILLS DATA
# ==================================================

def load_skills():

    with open("skills.txt", "r", encoding="utf-8") as file:
        return [
            line.strip().lower()
            for line in file
            if line.strip()
        ]


known_skills = load_skills()

synonyms = {
    "ml": "machine learning",
    "dl": "deep learning",
    "powerbi": "power bi",
    "sklearn": "scikit-learn",
    "scikit learn": "scikit-learn",
    "nodejs": "node js",
    "reactjs": "react js",
    "js": "javascript",
    "artificial intelligence": "ai",
    "natural language processing": "nlp"
}


def find_skills(text, skills):

    text = text.lower()

    for short, full in synonyms.items():
        text = re.sub(
            r"\b" + re.escape(short) + r"\b",
            full,
            text
        )

    found = []

    for skill in skills:
        if re.search(
            r"\b" + re.escape(skill) + r"\b",
            text
        ):
            found.append(skill)

    return found


# ==================================================
# REUSABLE METRIC CARD
# ==================================================

def metric_card(label, value):

    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">{label}</div>
        <div class="metric-value">{value}</div>
    </div>
    """, unsafe_allow_html=True)


# ==================================================
# HOME PAGE
# ==================================================

if page == "home":

    st.markdown("""
    <div class="main-heading">
        Find Your Next Career Opportunity
    </div>

    <div class="sub-heading">
        Analyse your resume, compare your skills with job requirements,
        and discover opportunities to strengthen your professional profile.
    </div>
    """, unsafe_allow_html=True)

    # Dashboard metrics

    st.markdown(
        '<div class="section-heading">Your Dashboard</div>',
        unsafe_allow_html=True
    )

    result = st.session_state.result

    latest_score = (
        f"{result['score']:.1f}%"
        if result and not result.get("empty")
        else "—"
    )

    matched_skills = (
        len(result["have"])
        if result and not result.get("empty")
        else 0
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        metric_card(
            "Total Match Checks",
            st.session_state.total_checks
        )

    with col2:
        metric_card(
            "Latest Match Score",
            latest_score
        )

    with col3:
        metric_card(
            "Matched Skills",
            matched_skills
        )

    # Features

    st.markdown(
        '<div class="section-heading">Explore Features</div>',
        unsafe_allow_html=True
    )

    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown("""
        <div class="info-card">
            <h3>📄 Resume Analysis</h3>
            <p>
                Upload your resume and identify the
                professional skills present in it.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div class="info-card">
            <h3>🎯 Job Matching</h3>
            <p>
                Compare your resume against job
                descriptions to understand compatibility.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown("""
        <div class="info-card">
            <h3>📊 Skill Gap Analysis</h3>
            <p>
                Identify missing skills and discover
                areas that may need improvement.
            </p>
        </div>
        """, unsafe_allow_html=True)

    # Call to action

    st.markdown("""
    <div class="hero-card">
        <h3>Ready to analyse your resume?</h3>
        <p>
            Discover how your skills align with your
            desired job opportunity.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.link_button(
        "Start Resume Matching →",
        "?page=matcher",
        type="primary"
    )


# ==================================================
# RESUME MATCHER PAGE
# ==================================================

elif page == "matcher":

    st.markdown("""
    <div class="main-heading">
        Resume Analysis
    </div>

    <div class="sub-heading">
        Upload your resume and compare it with a job description
        to discover your skill compatibility.
    </div>
    """, unsafe_allow_html=True)

    # Resume upload

    st.markdown(
        '<div class="section-heading">01. Upload Your Resume</div>',
        unsafe_allow_html=True
    )

    resume_file = st.file_uploader(
        "Choose your resume",
        type=["pdf", "txt"]
    )

    resume_text = ""

    if resume_file is not None:

        if resume_file.name.lower().endswith(".pdf"):

            try:
                reader = PdfReader(resume_file)

                for pdf_page in reader.pages:
                    resume_text += pdf_page.extract_text() or ""

            except Exception:
                st.error("Unable to read this PDF.")

        else:

            try:
                resume_text = resume_file.read().decode("utf-8")

            except Exception:
                st.error("Unable to read this text file.")

    if not resume_text.strip():

        resume_text = st.text_area(
            "Or paste your resume here",
            height=200,
            placeholder="Paste your resume content..."
        )

    # Job description

    st.markdown(
        '<div class="section-heading">02. Job Description</div>',
        unsafe_allow_html=True
    )

    job_text = st.text_area(
        "Paste the job description",
        height=200,
        placeholder="Paste the complete job description..."
    )

    # Buttons

    col1, col2 = st.columns(2)

    with col1:
        check = st.button(
            "Analyse Resume",
            use_container_width=True
        )

    with col2:
        reset = st.button(
            "Reset Results",
            use_container_width=True
        )

    if reset:
        st.session_state.result = None
        st.rerun()

    # Analysis

    if check:

        if not resume_text.strip() or not job_text.strip():

            st.warning(
                "Please provide both your resume and job description."
            )

        else:

            resume_skills = find_skills(
                resume_text,
                known_skills
            )

            job_skills = find_skills(
                job_text,
                known_skills
            )

            if not job_skills:

                st.session_state.result = {
                    "empty": True
                }

            else:

                have = [
                    skill for skill in job_skills
                    if skill in resume_skills
                ]

                missing = [
                    skill for skill in job_skills
                    if skill not in resume_skills
                ]

                extra = [
                    skill for skill in resume_skills
                    if skill not in job_skills
                ]

                score = (
                    len(have) / len(job_skills)
                ) * 100

                st.session_state.result = {
                    "empty": False,
                    "have": have,
                    "missing": missing,
                    "extra": extra,
                    "score": score
                }

                st.session_state.total_checks += 1

    # Display results

    result = st.session_state.result

    if result:

        st.markdown("---")

        st.markdown(
            '<div class="section-heading">Analysis Results</div>',
            unsafe_allow_html=True
        )

        if result.get("empty"):

            st.info(
                "No recognised skills found in the job description."
            )

        else:

            have = result["have"]
            missing = result["missing"]
            extra = result["extra"]
            score = result["score"]

            st.markdown(
                '<div class="section-heading">Your Match Score</div>',
                unsafe_allow_html=True
            )

            st.metric(
                "Resume Match Score",
                f"{score:.1f}%"
            )

            st.progress(
                min(int(score), 100)
            )

            c1, c2, c3 = st.columns(3)

            with c1:
                st.success(
                    "Matched Skills\n\n"
                    + (", ".join(have) or "None")
                )

            with c2:
                st.warning(
                    "Skills to Learn\n\n"
                    + (", ".join(missing) or "None")
                )

            with c3:
                st.info(
                    "Additional Skills\n\n"
                    + (", ".join(extra) or "None")
                )

            # Chart

            st.markdown(
                '<div class="section-heading">Skill Analysis</div>',
                unsafe_allow_html=True
            )

            chart_data = pd.DataFrame(
                {
                    "Count": [
                        len(have),
                        len(missing),
                        len(extra)
                    ]
                },
                index=[
                    "Matched",
                    "Missing",
                    "Additional"
                ]
            )

            st.bar_chart(chart_data)

            # Report

            report = (
                "RESUME JOB MATCHER REPORT\n\n"
                f"Match Score: {score:.1f}%\n\n"
                f"Matched Skills: {', '.join(have)}\n\n"
                f"Missing Skills: {', '.join(missing)}\n\n"
                f"Additional Skills: {', '.join(extra)}\n"
            )

            st.download_button(
                "Download Analysis Report",
                report,
                file_name="resume_match_report.txt",
                mime="text/plain"
            )


# ==================================================
# ABOUT PAGE
# ==================================================

elif page == "about":

    st.markdown("""
    <div class="main-heading">
        About Resume Matcher
    </div>

    <div class="sub-heading">
        A simple and practical tool designed to help
        job seekers understand their resume compatibility.
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="info-card">
        <h3>🎯 Our Purpose</h3>
        <p>
            Resume Matcher compares the skills mentioned in
            your resume with the requirements of a job description.
            It helps you identify matching skills and potential
            areas for improvement.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(
        '<div class="section-heading">Technology Stack</div>',
        unsafe_allow_html=True
    )

    tech1, tech2, tech3, tech4 = st.columns(4)

    with tech1:
        metric_card("Language", "Python")

    with tech2:
        metric_card("Framework", "Streamlit")

    with tech3:
        metric_card("Data Processing", "Pandas")

    with tech4:
        metric_card("PDF Processing", "PyPDF")

    st.markdown(
        '<div class="section-heading">Key Features</div>',
        unsafe_allow_html=True
    )

    st.markdown("""
    - Resume upload in PDF and TXT formats.
    - Job description comparison.
    - Resume match score calculation.
    - Matched and missing skill identification.
    - Additional skill identification.
    - Visual skill analysis.
    - Downloadable analysis report.
    """)


# ==================================================
# FOOTER
# ==================================================

st.markdown("""
<div class="custom-footer">
    Resume Matcher | Built with Python and Streamlit
</div>
""", unsafe_allow_html=True)
