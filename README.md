Last login: Fri Nov 27 17:23:44 on ttys000
pragyanshukla@Pragyans-MacBook-Air ~ % mkdir resume_project
cd resume_project
mkdir: resume_project: File exists
pragyanshukla@Pragyans-MacBook-Air resume_project % python3 --version   
Python 3.9.6
pragyanshukla@Pragyans-MacBook-Air resume_project % [200~python3 -m venv venv~
zsh: bad pattern: [200~python3
pragyanshukla@Pragyans-MacBook-Air resume_project % python3 -m venv venv
pragyanshukla@Pragyans-MacBook-Air resume_project % source venv/bin/activate
(venv) pragyanshukla@Pragyans-MacBook-Air resume_project % owpip install streamlit pypdf
zsh: command not found: owpip
(venv) pragyanshukla@Pragyans-MacBook-Air resume_project % pip install streamlit pypdf
Collecting streamlit
  Downloading streamlit-1.50.0-py3-none-any.whl (10.1 MB)
     |████████████████████████████████| 10.1 MB 4.3 MB/s 
Collecting pypdf
  Downloading pypdf-6.21.4-py3-none-any.whl (410 kB)
     |████████████████████████████████| 410 kB 11.6 MB/s 
Collecting pyarrow>=7.0
  Downloading pyarrow-21.0.0-cp39-cp39-macosx_12_0_arm64.whl (31.2 MB)
     |████████████████████████████████| 31.2 MB 16.0 MB/s 
Collecting blinker<2,>=1.5.0
  Downloading blinker-1.9.0-py3-none-any.whl (8.5 kB)
Collecting requests<3,>=2.27
  Downloading requests-2.32.5-py3-none-any.whl (64 kB)
     |████████████████████████████████| 64 kB 16.1 MB/s 
Collecting numpy<3,>=1.23
  Downloading numpy-2.0.2-cp39-cp39-macosx_14_0_arm64.whl (5.3 MB)
     |████████████████████████████████| 5.3 MB 23.1 MB/s 
Collecting typing-extensions<5,>=4.4.0
  Downloading typing_extensions-4.16.0-py3-none-any.whl (45 kB)
     |████████████████████████████████| 45 kB 17.8 MB/s 
Collecting tornado!=6.5.0,<7,>=6.0.3
  Downloading tornado-6.5.10-cp39-abi3-macosx_10_9_universal2.whl (465 kB)
     |████████████████████████████████| 465 kB 30.1 MB/s 
Collecting altair!=5.4.0,!=5.4.1,<6,>=4.0
  Downloading altair-5.5.0-py3-none-any.whl (731 kB)
     |████████████████████████████████| 731 kB 20.3 MB/s 
Collecting pillow<12,>=7.1.0
  Downloading pillow-11.3.0-cp39-cp39-macosx_11_0_arm64.whl (4.7 MB)
     |████████████████████████████████| 4.7 MB 24.2 MB/s 
Collecting packaging<26,>=20
  Downloading packaging-25.0-py3-none-any.whl (66 kB)
     |████████████████████████████████| 66 kB 13.3 MB/s 
Collecting pandas<3,>=1.4.0
  Downloading pandas-2.3.3-cp39-cp39-macosx_11_0_arm64.whl (10.8 MB)
     |████████████████████████████████| 10.8 MB 22.2 MB/s 
Collecting tenacity<10,>=8.1.0
  Downloading tenacity-9.1.2-py3-none-any.whl (28 kB)
Collecting pydeck<1,>=0.8.0b4
  Downloading pydeck-0.9.3-py2.py3-none-any.whl (11.4 MB)
     |████████████████████████████████| 11.4 MB 16.4 MB/s 
Collecting protobuf<7,>=3.20
  Downloading protobuf-6.33.6-cp39-abi3-macosx_10_9_universal2.whl (427 kB)
     |████████████████████████████████| 427 kB 21.1 MB/s 
Collecting gitpython!=3.1.19,<4,>=3.0.7
  Downloading gitpython-3.2.1-py3-none-any.whl (231 kB)
     |████████████████████████████████| 231 kB 11.6 MB/s 
Collecting toml<2,>=0.10.1
  Downloading toml-0.10.2-py2.py3-none-any.whl (16 kB)
Collecting cachetools<7,>=4.0
  Downloading cachetools-6.2.6-py3-none-any.whl (11 kB)
Collecting click<9,>=7.0
  Downloading click-8.1.8-py3-none-any.whl (98 kB)
     |████████████████████████████████| 98 kB 18.3 MB/s 
Collecting jinja2
  Downloading jinja2-3.1.6-py3-none-any.whl (134 kB)
     |████████████████████████████████| 134 kB 21.7 MB/s 
Collecting jsonschema>=3.0
  Downloading jsonschema-4.25.1-py3-none-any.whl (90 kB)
     |████████████████████████████████| 90 kB 35.0 MB/s 
Collecting narwhals>=1.14.2
  Downloading narwhals-2.21.0-py3-none-any.whl (451 kB)
     |████████████████████████████████| 451 kB 22.4 MB/s 
Collecting gitdb<5,>=4.0.1
  Downloading gitdb-4.0.12-py3-none-any.whl (62 kB)
     |████████████████████████████████| 62 kB 5.9 MB/s 
Collecting smmap<6,>=3.0.1
  Downloading smmap-5.0.3-py3-none-any.whl (24 kB)
Collecting referencing>=0.28.4
  Downloading referencing-0.36.2-py3-none-any.whl (26 kB)
Collecting attrs>=22.2.0
  Downloading attrs-26.1.0-py3-none-any.whl (67 kB)
     |████████████████████████████████| 67 kB 16.4 MB/s 
Collecting jsonschema-specifications>=2023.03.6
  Downloading jsonschema_specifications-2025.9.1-py3-none-any.whl (18 kB)
Collecting rpds-py>=0.7.1
  Downloading rpds_py-0.27.1-cp39-cp39-macosx_11_0_arm64.whl (354 kB)
     |████████████████████████████████| 354 kB 34.1 MB/s 
Collecting pytz>=2020.1
  Downloading pytz-2026.6-py2.py3-none-any.whl (506 kB)
     |████████████████████████████████| 506 kB 18.4 MB/s 
Collecting python-dateutil>=2.8.2
  Downloading python_dateutil-3.0.0-py2.py3-none-any.whl (94 kB)
     |████████████████████████████████| 94 kB 17.1 MB/s 
Collecting tzdata>=2022.7
  Downloading tzdata-2026.6-py2.py3-none-any.whl (348 kB)
     |████████████████████████████████| 348 kB 26.5 MB/s 
Collecting MarkupSafe>=2.0
  Downloading markupsafe-3.0.4-cp39-cp39-macosx_11_0_arm64.whl (12 kB)
Collecting six>=1.6
  Downloading six-1.17.0-py2.py3-none-any.whl (11 kB)
Collecting certifi>=2017.4.17
  Downloading certifi-2026.11.20-py3-none-any.whl (127 kB)
     |████████████████████████████████| 127 kB 32.7 MB/s 
Collecting idna<4,>=2.5
  Downloading idna-3.20-py3-none-any.whl (69 kB)
     |████████████████████████████████| 69 kB 30.8 MB/s 
Collecting charset_normalizer<4,>=2
  Downloading charset_normalizer-3.5.3-cp39-cp39-macosx_10_9_universal2.whl (412 kB)
     |████████████████████████████████| 412 kB 19.9 MB/s 
Collecting urllib3<3,>=1.21.1
  Downloading urllib3-2.6.3-py3-none-any.whl (131 kB)
     |████████████████████████████████| 131 kB 16.1 MB/s 
Installing collected packages: typing-extensions, rpds-py, attrs, referencing, tzdata, smmap, six, MarkupSafe, jsonschema-specifications, urllib3, pytz, python-dateutil, packaging, numpy, narwhals, jsonschema, jinja2, idna, gitdb, charset-normalizer, certifi, tornado, toml, tenacity, requests, pydeck, pyarrow, protobuf, pillow, pandas, gitpython, click, cachetools, blinker, altair, streamlit, pypdf
Successfully installed MarkupSafe-3.0.4 altair-5.5.0 attrs-26.1.0 blinker-1.9.0 cachetools-6.2.6 certifi-2026.11.20 charset-normalizer-3.5.3 click-8.1.8 gitdb-4.0.12 gitpython-3.2.1 idna-3.20 jinja2-3.1.6 jsonschema-4.25.1 jsonschema-specifications-2025.9.1 narwhals-2.21.0 numpy-2.0.2 packaging-25.0 pandas-2.3.3 pillow-11.3.0 protobuf-6.33.6 pyarrow-21.0.0 pydeck-0.9.3 pypdf-6.21.4 python-dateutil-3.0.0 pytz-2026.6 referencing-0.36.2 requests-2.32.5 rpds-py-0.27.1 six-1.17.0 smmap-5.0.3 streamlit-1.50.0 tenacity-9.1.2 toml-0.10.2 tornado-6.5.10 typing-extensions-4.16.0 tzdata-2026.6 urllib3-2.6.3
WARNING: You are using pip version 21.2.4; however, version 26.0.1 is available.
You should consider upgrading via the '/Users/pragyanshukla/resume_project/venv/bin/python3 -m pip install --upgrade pip' command.
(venv) pragyanshukla@Pragyans-MacBook-Air resume_project % >....                                                        
uploaded_pdf = st.file_uploader("Upload your resume (PDF)", type=["pdf"])

if uploaded_pdf is not None:
    resume_text = read_pdf(uploaded_pdf)

    if not resume_text.strip():
        st.error("No readable text found in this PDF. Try a text-based PDF (like one exported from Google Docs or Word).")
    else:
        results = []
        for role, info in ROLES.items():
            matched = [s for s in info["skills"] if re.search(r'(?<![a-z0-9])' + re.escape(s) + r'(?![a-z0-9])', resume_text)]
            missing = [s for s in info["skills"] if s not in matched]
            score = int((len(matched) / len(info["skills"])) * 100)
            results.append((score, role, matched, missing, info["advice"]))

        results.sort(reverse=True)
        best_score, best_role, _, _, _ = results[0]

        st.success(f"Top Match: **{best_role}** ({best_score}% skill match)")

        for score, role, matched, missing, advice in results:
            st.subheader(f"{role} — {score}%")
            st.progress(score / 100)
(venv) pragyanshukla@Pragyans-MacBook-Air resume_project % >....                                                                                                                                               
from pypdf import PdfReader
import streamlit as st

st.set_page_config(page_title="Resume Skill & Career Recommender", page_icon="🎯")

ROLES = {
    "Data & AI": {
        "skills": ["python", "sql", "machine learning", "pandas", "numpy", "statistics", "power bi", "tableau"],
        "advice": "Practice SQL + Python data projects and learn basic machine learning."
    },
    "Web Development": {
        "skills": ["html", "css", "javascript", "react", "node.js", "git", "sql"],
        "advice": "Build 2–3 complete websites and push your code to GitHub."
    },
    "Core Software / Programming": {
        "skills": ["c", "c++", "java", "python", "data structures", "algorithms", "oop", "git"],
        "advice": "Practice data structures, problem solving, and object-oriented programming."
    }
}

def read_pdf(file):
    reader = PdfReader(file)
    text = ""
    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text + " "
    return text.lower()

st.title("🎯 Resume Skill Analysis & Career Recommender")
st.write("Upload a PDF resume to see matched skills, missing skills, and suggested roles.")

uploaded_pdf = st.file_uploader("Upload your resume (PDF)", type=["pdf"])

if uploaded_pdf is not None:
    resume_text = read_pdf(uploaded_pdf)

    if not resume_text.strip():
        st.error("No readable text found in this PDF. Try a text-based PDF (like one exported from Google Docs or Word).")
    else:
        results = []
        for role, info in ROLES.items():
            matched = [s for s in info["skills"] if re.search(r'(?<![a-z0-9])' + re.escape(s) + r'(?![a-z0-9])', resume_text)]
            missing = [s for s in info["skills"] if s not in matched]
            score = int((len(matched) / len(info["skills"])) * 100)
            results.append((score, role, matched, missing, info["advice"]))

        results.sort(reverse=True)
        best_score, best_role, _, _, _ = results[0]

        st.success(f"Top Match: **{best_role}** ({best_score}% skill match)")

        for score, role, matched, missing, advice in results:
            st.subheader(f"{role} — {score}%")
            st.progress(score / 100)
            st.write("**Found skills:**", ", ".join(matched) if matched else "None detected")
            st.write("**Skills to add:**", ", ".join(missing) if missing else "All listed skills found!")
            st.caption(f"Next step: {advice}")
EOF
(venv) pragyanshukla@Pragyans-MacBook-Air resume_project % streamlit run app.py

      👋 Welcome to Streamlit!

      If you'd like to receive helpful onboarding emails, news, offers, promotions,
      and the occasional swag, please enter your email address below. Otherwise,
      leave this field blank.

      Email:  
/Users/pragyanshukla/resume_project/venv/lib/python3.9/site-packages/urllib3/__init__.py:35: NotOpenSSLWarning: urllib3 v2 only supports OpenSSL 1.1.1+, currently the 'ssl' module is compiled with 'LibreSSL 2.8.3'. See: https://github.com/urllib3/urllib3/issues/3020
  warnings.warn(

  You can find our privacy policy at https://streamlit.io/privacy-policy

  Summary:
  - This open source library collects usage statistics.
  - We cannot see and do not store information contained inside Streamlit apps,
    such as text, charts, images, etc.
  - Telemetry data is stored in servers in the United States.
  - If you'd like to opt out, add the following to ~/.streamlit/config.toml,
    creating that file if necessary:

    [browser]
    gatherUsageStats = false


  You can now view your Streamlit app in your browser.

  Local URL: http://localhost:8501
  Network URL: http://192.168.29.22:8501

  For better performance, install the Watchdog module:

  $ xcode-select --install
  $ pip install watchdog
            
Ignoring wrong pointing object 8 0 (offset 0)
Ignoring wrong pointing object 22 0 (offset 0)
Ignoring wrong pointing object 23 0 (offset 0)

pip freeze > requirements.txt
^C  Stopping...
(venv) pragyanshukla@Pragyans-MacBook-Air resume_project % pip freeze > requirements.txt
(venv) pragyanshukla@Pragyans-MacBook-Air resume_project % ls
app.py			requirements.txt	venv
(venv) pragyanshukla@Pragyans-MacBook-Air resume_project % >....                                                        
            "python", "sql", "machine learning", "pandas",
            "numpy", "statistics", "power bi", "tableau"
        ],
        "roadmap": "Build 2 end-to-end data/ML projects, practice SQL joins/aggregations, and document results on GitHub.",
        "projects": [
            "Sales or student performance dashboard using Python and SQL",
            "End-to-end classification or prediction model with clean evaluation metrics"
        ],
    },
    "Web Development": {
        "skills": ["html", "css", "javascript", "react", "node.js", "git", "sql"],
        "roadmap": "Ship 2–3 responsive full-stack or frontend apps, use Git branches cleanly, and deploy live demos.",
        "projects": [
            "Interactive portfolio or task tracker built with React and a backend API",
            "Database-backed web app with authentication and CRUD workflows"
        ],
    },
    "Core Software / Programming": {
        "skills": ["c", "c++", "java", "python", "data structures", "algorithms", "oop", "git"],
        "roadmap": "Strengthen DSA problem-solving, OOP design patterns, and clean modular code with Git version control.",
        "projects": [
            "Custom data structure or algorithm visualizer in C++ or Python",
            "Modular CLI or desktop utility demonstrating OOP and unit tests"
        ],
    },
}
EOF
zsh: is a directory: roles_data.py
(venv) pragyanshukla@Pragyans-MacBook-Air resume_project % ls -la roles_data.py && head -n 8 roles_data.py
total 16
drwxr-xr-x  3 pragyanshukla  staff    96 28 Nov 10:48 .
drwxr-xr-x  7 pragyanshukla  staff   224 28 Nov 10:45 ..
-rw-r--r--@ 1 pragyanshukla  staff  6148 28 Nov 10:48 .DS_Store
head: Error reading roles_data.py
(venv) pragyanshukla@Pragyans-MacBook-Air resume_project % >....                                                        
            "python", "sql", "machine learning", "pandas",
            "numpy", "statistics", "power bi", "tableau"
        ],
        "roadmap": "Build 2 end-to-end data/ML projects, practice SQL joins/aggregations, and document results on GitHub.",
        "projects": [
            "Sales or student performance dashboard using Python and SQL",
            "End-to-end classification or prediction model with clean evaluation metrics"
        ],
    },
    "Web Development": {
        "skills": ["html", "css", "javascript", "react", "node.js", "git", "sql"],
        "roadmap": "Ship 2–3 responsive full-stack or frontend apps, use Git branches cleanly, and deploy live demos.",
        "projects": [
            "Interactive portfolio or task tracker built with React and a backend API",
            "Database-backed web app with authentication and CRUD workflows"
        ],
    },
    "Core Software / Programming": {
        "skills": ["c", "c++", "java", "python", "data structures", "algorithms", "oop", "git"],
        "roadmap": "Strengthen DSA problem-solving, OOP design patterns, and clean modular code with Git version control.",
        "projects": [
            "Custom data structure or algorithm visualizer in C++ or Python",
            "Modular CLI or desktop utility demonstrating OOP and unit tests"
        ],
    },
}
EOF
(venv) pragyanshukla@Pragyans-MacBook-Air resume_project % rm -rf roles_data.py
(venv) pragyanshukla@Pragyans-MacBook-Air resume_project % cat << 'EOF' > roles_data.py
heredoc> >....                                                                                                          
            "python", "sql", "machine learning", "pandas",
            "numpy", "statistics", "power bi", "tableau"
        ],
        "roadmap": "Build 2 end-to-end data/ML projects, practice SQL joins/aggregations, and document results on GitHub.",
        "projects": [
            "Sales or student performance dashboard using Python and SQL",
            "End-to-end classification or prediction model with clean evaluation metrics"
        ],
    },
    "Web Development": {
        "skills": ["html", "css", "javascript", "react", "node.js", "git", "sql"],
        "roadmap": "Ship 2–3 responsive full-stack or frontend apps, use Git branches cleanly, and deploy live demos.",
        "projects": [
            "Interactive portfolio or task tracker built with React and a backend API",
            "Database-backed web app with authentication and CRUD workflows"
        ],
    },
    "Core Software / Programming": {
        "skills": ["c", "c++", "java", "python", "data structures", "algorithms", "oop", "git"],
        "roadmap": "Strengthen DSA problem-solving, OOP design patterns, and clean modular code with Git version control.",
        "projects": [
            "Custom data structure or algorithm visualizer in C++ or Python",
            "Modular CLI or desktop utility demonstrating OOP and unit tests"
        ],
    },
}
EOF
(venv) pragyanshukla@Pragyans-MacBook-Air resume_project % ls -la roles_data.py && head -n 5 roles_data.py
-rw-r--r--  1 pragyanshukla  staff  1403 28 Nov 11:46 roles_data.py
CAREER_ROLES = {
    "Data & AI": {
        "skills": [
            "python", "sql", "machine learning", "pandas",
            "numpy", "statistics", "power bi", "tableau"
(venv) pragyanshukla@Pragyans-MacBook-Air resume_project % cat << 'EOF' > pdf_parser.py
import re
from pypdf import PdfReader


def extract_resume_text(uploaded_file) -> tuple[str, int]:
    """Extract text from an uploaded PDF and return (cleaned_text, page_count)."""
    reader = PdfReader(uploaded_file)
    page_count = len(reader.pages)
    pages_text = []

    for page in reader.pages:
        content = page.extract_text() or ""
        if content.strip():
            pages_text.append(content)

    raw_text = "\n".join(pages_text)
    cleaned = re.sub(r"\s+", " ", raw_text).strip().lower()
    return cleaned, page_count
EOF
(venv) pragyanshukla@Pragyans-MacBook-Air resume_project % >....                                                        
            "role": role_name,
            "score": score,
            "matched": matched,
            "missing": missing,
            "roadmap": info["roadmap"],
            "projects": info["projects"],
        })

    results.sort(key=lambda item: item["score"], reverse=True)
    return results


def build_report_markdown(results: list[dict], page_count: int) -> str:
    """Create a downloadable Markdown career summary."""
    lines = [
        "# Resume Skill Analysis & Career Report",
        f"- **Pages Analyzed:** {page_count}",
        "",
    ]
    for item in results:
        lines.append(f"## {item['role']} — {item['score']}% Match")
        lines.append(f"- **Matched Skills:** {', '.join(item['matched']) or 'None detected'}")
        lines.append(f"- **Missing Skills:** {', '.join(item['missing']) or 'All listed skills found!'}")
        lines.append(f"- **Next Steps:** {item['roadmap']}")
        for proj in item["projects"]:
            lines.append(f"  - Project idea: {proj}")
        lines.append("")
    return "\n".join(lines)
EOF
(venv) pragyanshukla@Pragyans-MacBook-Air resume_project % >....                                                        
    st.subheader("Detailed Career Recommendations")
    for item in results:
        with st.expander(f"{item['role']} — {item['score']}% Match", expanded=(item["role"] == top_match["role"])):
            st.write("**Matched skills:**", ", ".join(item["matched"]) if item["matched"] else "None detected")
            st.write("**Skills to add:**", ", ".join(item["missing"]) if item["missing"] else "All listed skills found!")
            st.write("**Recommended roadmap:**", item["roadmap"])
            st.write("**Suggested portfolio projects:**")
            for proj in item["projects"]:
                st.write(f"- {proj}")

    if custom_jd.strip():
        all_known_skills = sorted({s for info in CAREER_ROLES.values() for s in info["skills"]})
        jd_skills = [s for s in all_known_skills if skill_present(s, custom_jd.lower())]
        if jd_skills:
            matched_jd = [s for s in jd_skills if skill_present(s, resume_text)]
            missing_jd = [s for s in jd_skills if s not in matched_jd]
            st.subheader("Custom Job Description Check")
            st.write("**Matched JD skills:**", ", ".join(matched_jd) if matched_jd else "None")
            st.write("**Missing JD skills:**", ", ".join(missing_jd) if missing_jd else "None")

    report_md = build_report_markdown(results, page_count)
    st.download_button(
        label="Download Career Report (.md)",
        data=report_md,
        file_name="career_recommendation_report.md",
        mime="text/markdown",
    )
EOF
(venv) pragyanshukla@Pragyans-MacBook-Air resume_project % printf "streamlit\npypdf\n" > requirements.txt
streamlit run app.py

  You can now view your Streamlit app in your browser.

  Local URL: http://localhost:8501
  Network URL: http://10.181.30.86:8501

  For better performance, install the Watchdog module:

  $ xcode-select --install
  $ pip install watchdog
            
Ignoring wrong pointing object 8 0 (offset 0)
Ignoring wrong pointing object 22 0 (offset 0)
Ignoring wrong pointing object 23 0 (offset 0)
git status
git add app.py roles_data.py pdf_parser.py recommender.py requirements.txt
git commit -m "Modularize resume recommender and add JD & report features"
git push

^C  Stopping...
(venv) pragyanshukla@Pragyans-MacBook-Air resume_project % >....                                                        
        "skills": ["html", "css", "javascript", "react", "node.js", "git", "sql"],
        "roadmap": "Ship 2–3 responsive full-stack or frontend apps, use Git branches cleanly, and deploy live demos.",
        "projects": [
            "Interactive portfolio or task tracker built with React and a backend API",
            "Database-backed web app with authentication and CRUD workflows"
        ],
    },
    "Core Software / Programming": {
        "skills": ["c", "c++", "java", "python", "data structures", "algorithms", "oop", "git"],
        "roadmap": "Strengthen DSA problem-solving, OOP design patterns, and clean modular code with Git version control.",
        "projects": [
            "Custom data structure or algorithm visualizer in C++ or Python",
            "Modular CLI or desktop utility demonstrating OOP and unit tests"
        ],
    },
}

SKILL_ALIASES = {
    "machine learning": ["machine learning", "ml", "scikit-learn", "sklearn"],
    "c++": ["c++", "cpp"],
    "javascript": ["javascript", "js"],
    "react": ["react", "reactjs", "react.js"],
    "node.js": ["node.js", "nodejs", "node"],
    "data structures": ["data structures", "dsa", "data structure"],
    "oop": ["oop", "object-oriented programming", "object oriented programming"],
    "power bi": ["power bi", "powerbi"],
}
EOF
(venv) pragyanshukla@Pragyans-MacBook-Air resume_project % >....                                                        
        "Experience / Internships": bool(re.search(r"\b(experience|internship|internships|work history)\b", normalized_text)),
    }

    has_github = "github" in normalized_text
    has_linkedin = "linkedin" in normalized_text
    has_email = bool(re.search(r"[a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,}", normalized_text))

    tips = []
    if word_count < 120:
        tips.append("Resume text looks quite short—expand project impact, tools used, and measurable outcomes.")
    if page_count > 2:
        tips.append("Consider keeping a student resume concise (1–2 pages) for quick recruiter scanning.")
    if not sections["Projects"]:
        tips.append("Add a dedicated Projects section with links and tech stacks to back up listed skills.")
    if not has_github:
        tips.append("Include a GitHub profile link so reviewers can inspect your code.")
    if not has_email:
        tips.append("Make sure a clear email address is included in the header.")

    return {
        "word_count": word_count,
        "sections": sections,
        "has_github": has_github,
        "has_linkedin": has_linkedin,
        "has_email": has_email,
        "tips": tips,
    }
EOF
(venv) pragyanshukla@Pragyans-MacBook-Air resume_project % >....                                                        
              <h2 style="margin:0 0 8px 0;">{escape(item['role'])} — {item['score']}% ({escape(item['readiness'])})</h2> 
              <p><strong>Matched Skills:</strong> {matched_str}</p>
              <p><strong>Missing Skills:</strong> {missing_str}</p>
              <p><strong>Roadmap:</strong> {roadmap_str}</p>
              <p><strong>Suggested Projects:</strong></p>
              <ul>{projects_html}</ul>
            </div>
            """
        )

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <title>Career Recommendation Report</title>
  <style>
    body {{ font-family: Arial, sans-serif; max-width: 820px; margin: 32px auto; padding: 0 16px; color: #1f2328; }}
    h1 {{ margin-bottom: 4px; }}
    .meta {{ color: #57606a; margin-bottom: 24px; }}
  </style>
</head>
<body>
  <h1>Resume Skill Analysis &amp; Career Report</h1>
  <div class="meta">Pages Analyzed: {page_count}</div>
  {''.join(cards)}
</body>
</html>"""
EOF
(venv) pragyanshukla@Pragyans-MacBook-Air resume_project % >....                                                        
                st.metric("Job Description Keyword Match", f"{jd_res['score']}%")
                st.progress(min(max(jd_res["score"] / 100.0, 0.0), 1.0))
                st.write("**Matched JD skills:**", ", ".join(jd_res["matched"]) if jd_res["matched"] else "None")
                st.write("**Missing JD skills:**", ", ".join(jd_res["missing"]) if jd_res["missing"] else "None")
            else:
                st.info("No tracked skills were detected in the pasted job description.")
        else:
            st.info("Paste a job description in the sidebar to see how well your resume aligns with a specific posting.")

    st.divider()
    dl1, dl2 = st.columns(2)
    with dl1:
        st.download_button(
            label="⬇️ Download Report (.md)",
            data=build_report_markdown(results, page_count),
            file_name="career_recommendation_report.md",
            mime="text/markdown",
            use_container_width=True,
        )
    with dl2:
        st.download_button(
            label="⬇️ Download Printable Report (.html)",
            data=build_report_html(results, page_count),
            file_name="career_recommendation_report.html",
            mime="text/html",
            use_container_width=True,
        )
EOF
(venv) pragyanshukla@Pragyans-MacBook-Air resume_project % streamlit run app.py

  You can now view your Streamlit app in your browser.

  Local URL: http://localhost:8501
  Network URL: http://10.181.30.86:8501

  For better performance, install the Watchdog module:

  $ xcode-select --install
  $ pip install watchdog
            
2026-11-28 12:14:26.490 Uncaught app execution
Traceback (most recent call last):
  File "/Users/pragyanshukla/resume_project/venv/lib/python3.9/site-packages/streamlit/runtime/scriptrunner/exec_code.py", line 128, in exec_func_with_error_handling
    result = func()
  File "/Users/pragyanshukla/resume_project/venv/lib/python3.9/site-packages/streamlit/runtime/scriptrunner/script_runner.py", line 669, in code_to_exec
    exec(code, module.__dict__)  # noqa: S102
  File "/Users/pragyanshukla/resume_project/app.py", line 3, in <module>
    from recommender import (
  File "/Users/pragyanshukla/resume_project/recommender.py", line 14, in <module>
    def skill_present(skill: str, normalized_text: str, aliases: dict | None = None) -> bool:
TypeError: unsupported operand type(s) for |: 'type' and 'NoneType'
^C  Stopping...
(venv) pragyanshukla@Pragyans-MacBook-Air resume_project % >....                                                        
              <h2 style="margin:0 0 8px 0;">{escape(item['role'])} — {item['score']}% ({escape(item['readiness'])})</h2> 
              <p><strong>Matched Skills:</strong> {matched_str}</p>
              <p><strong>Missing Skills:</strong> {missing_str}</p>
              <p><strong>Roadmap:</strong> {roadmap_str}</p>
              <p><strong>Suggested Projects:</strong></p>
              <ul>{projects_html}</ul>
            </div>
            """
        )

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <title>Career Recommendation Report</title>
  <style>
    body {{ font-family: Arial, sans-serif; max-width: 820px; margin: 32px auto; padding: 0 16px; color: #1f2328; }}
    h1 {{ margin-bottom: 4px; }}
    .meta {{ color: #57606a; margin-bottom: 24px; }}
  </style>
</head>
<body>
  <h1>Resume Skill Analysis &amp; Career Report</h1>
  <div class="meta">Pages Analyzed: {page_count}</div>
  {''.join(cards)}
</body>
</html>"""
EOF
(venv) pragyanshukla@Pragyans-MacBook-Air resume_project % >....                                                        
              <h2 style="margin:0 0 8px 0;">{escape(item['role'])} — {item['score']}% ({escape(item['readiness'])})</h2> 
              <p><strong>Matched Skills:</strong> {matched_str}</p>
              <p><strong>Missing Skills:</strong> {missing_str}</p>
              <p><strong>Roadmap:</strong> {roadmap_str}</p>
              <p><strong>Suggested Projects:</strong></p>
              <ul>{projects_html}</ul>
            </div>
            """
        )

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <title>Career Recommendation Report</title>
  <style>
    body {{ font-family: Arial, sans-serif; max-width: 820px; margin: 32px auto; padding: 0 16px; color: #1f2328; }}
    h1 {{ margin-bottom: 4px; }}
    .meta {{ color: #57606a; margin-bottom: 24px; }}
  </style>
</head>
<body>
  <h1>Resume Skill Analysis &amp; Career Report</h1>
  <div class="meta">Pages Analyzed: {page_count}</div>
  {''.join(cards)}
</body>
</html>"""
EOF
(venv) pragyanshukla@Pragyans-MacBook-Air resume_project % head -n 5 recommender.py
from html import escape
import re
from typing import Optional


(venv) pragyanshukla@Pragyans-MacBook-Air resume_project % streamlit run app.py

  You can now view your Streamlit app in your browser.

  Local URL: http://localhost:8501
  Network URL: http://10.181.30.86:8501

  For better performance, install the Watchdog module:

  $ xcode-select --install
  $ pip install watchdog
            
Ignoring wrong pointing object 8 0 (offset 0)
Ignoring wrong pointing object 22 0 (offset 0)
Ignoring wrong pointing object 23 0 (offset 0)
2026-11-28 12:16:49.804 Please replace `use_container_width` with `width`.

`use_container_width` will be removed after 2025-12-31.

For `use_container_width=True`, use `width='stretch'`. For `use_container_width=False`, use `width='content'`.
2026-11-28 12:17:28.494 Please replace `use_container_width` with `width`.

`use_container_width` will be removed after 2025-12-31.

For `use_container_width=True`, use `width='stretch'`. For `use_container_width=False`, use `width='content'`.
2026-11-28 12:17:30.756 Please replace `use_container_width` with `width`.

`use_container_width` will be removed after 2025-12-31.

For `use_container_width=True`, use `width='stretch'`. For `use_container_width=False`, use `width='content'`.
2026-11-28 12:20:12.739 Please replace `use_container_width` with `width`.

`use_container_width` will be removed after 2025-12-31.

For `use_container_width=True`, use `width='stretch'`. For `use_container_width=False`, use `width='content'`.
2026-11-28 12:20:34.104 Please replace `use_container_width` with `width`.

`use_container_width` will be removed after 2025-12-31.

For `use_container_width=True`, use `width='stretch'`. For `use_container_width=False`, use `width='content'`.
2026-11-28 12:20:41.501 Please replace `use_container_width` with `width`.

`use_container_width` will be removed after 2025-12-31.

For `use_container_width=True`, use `width='stretch'`. For `use_container_width=False`, use `width='content'`.
2026-11-28 12:20:50.373 Please replace `use_container_width` with `width`.

`use_container_width` will be removed after 2025-12-31.

For `use_container_width=True`, use `width='stretch'`. For `use_container_width=False`, use `width='content'`.
^C  Stopping...
(venv) pragyanshukla@Pragyans-MacBook-Air resume_project % >....                                                        
        ],
    },
    "Core Software / Programming": {
        "skills": ["c", "c++", "java", "python", "data structures", "algorithms", "oop", "git"],
        "search_titles": [
            "Software Developer Intern",
            "Junior Software Engineer",
            "Python C++ Developer Intern",
        ],
        "roadmap": "Strengthen DSA problem-solving, OOP design patterns, and clean modular code with Git version control.",
        "projects": [
            "Custom data structure or algorithm visualizer in C++ or Python",
            "Modular CLI or desktop utility demonstrating OOP and unit tests"
        ],
    },
}

SKILL_ALIASES = {
    "machine learning": ["machine learning", "ml", "scikit-learn", "sklearn"],
    "c++": ["c++", "cpp"],
    "javascript": ["javascript", "js"],
    "react": ["react", "reactjs", "react.js"],
    "node.js": ["node.js", "nodejs", "node"],
    "data structures": ["data structures", "dsa", "data structure"],
    "oop": ["oop", "object-oriented programming", "object oriented programming"],
    "power bi": ["power bi", "powerbi"],
}
EOF
(venv) pragyanshukla@Pragyans-MacBook-Air resume_project % >....                                                        
              <h2 style="margin:0 0 8px 0;">{escape(item['role'])} — {item['score']}% ({escape(item['readiness'])})</h2> 
              <p><strong>Matched Skills:</strong> {matched_str}</p>
              <p><strong>Missing Skills:</strong> {missing_str}</p>
              <p><strong>Roadmap:</strong> {roadmap_str}</p>
              <p><strong>Suggested Projects:</strong></p>
              <ul>{projects_html}</ul>
            </div>
            """
        )

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <title>Career Recommendation Report</title>
  <style>
    body {{ font-family: Arial, sans-serif; max-width: 820px; margin: 32px auto; padding: 0 16px; color: #1f2328; }}
    h1 {{ margin-bottom: 4px; }}
    .meta {{ color: #57606a; margin-bottom: 24px; }}
  </style>
</head>
<body>
  <h1>Resume Skill Analysis &amp; Career Report</h1>
  <div class="meta">Pages Analyzed: {page_count}</div>
  {''.join(cards)}
</body>
</html>"""
EOF
(venv) pragyanshukla@Pragyans-MacBook-Air resume_project % >....                                                        
              <h2 style="margin:0 0 8px 0;">{escape(item['role'])} — {item['score']}% ({escape(item['readiness'])})</h2> 
              <p><strong>Matched Skills:</strong> {matched_str}</p>
              <p><strong>Missing Skills:</strong> {missing_str}</p>
              <p><strong>Roadmap:</strong> {roadmap_str}</p>
              <p><strong>Suggested Projects:</strong></p>
              <ul>{projects_html}</ul>
            </div>
            """
        )

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <title>Career Recommendation Report</title>
  <style>
    body {{ font-family: Arial, sans-serif; max-width: 820px; margin: 32px auto; padding: 0 16px; color: #1f2328; }}
    h1 {{ margin-bottom: 4px; }}
    .meta {{ color: #57606a; margin-bottom: 24px; }}
  </style>
</head>
<body>
  <h1>Resume Skill Analysis &amp; Career Report</h1>
  <div class="meta">Pages Analyzed: {page_count}</div>
  {''.join(cards)}
</body>
</html>"""
EOF
(venv) pragyanshukla@Pragyans-MacBook-Air resume_project % >....                                                        
    with tab_jobs:
        st.subheader(f"Recommended Job & Internship Searches for {top_match['role']}")
        matched_preview = ", ".join(top_match["matched"][:4]) if top_match["matched"] else "entry-level skills"
        st.write(
            f"Tailored using your top career fit (**{top_match['role']}**), matched resume skills "
            f"(**{matched_preview}**), and location (**{preferred_location or 'India'}**):"
        )

        job_cards = build_job_links(top_match, preferred_location)
        for card in job_cards:
            with st.container(border=True):
                st.markdown(f"### {card['title']}")
                st.caption(f"Search keywords: `{card['query']}` • Location: `{card['location']}`")
                btn_cols = st.columns(len(card["links"]))
                for idx, (platform, url) in enumerate(card["links"].items()):
                    btn_cols[idx].link_button(f"Open on {platform}", url, width="stretch")

    with tab_audit:
        st.subheader("Section & Profile Completeness")
        sec_cols = st.columns(4)
        for idx, (sec_name, present) in enumerate(audit["sections"].items()):
            sec_cols[idx].metric(sec_name, "Present" if present else "Missing")

        link_status = (
            f"GitHub: {'Yes' if audit['has_github'] else 'No'} | "
            f"LinkedIn: {'Yes' if audit['has_linkedin'] else 'No'} | "
            f"Email: {'Yes' if audit['has_email'] else 'No'}"
        )
        st.write("**Contact & Portfolio Signals:**", link_
heredoc> 
(venv) pragyanshukla@Pragyans-MacBook-Air resume_project % >....                                                        
              <h2 style="margin:0 0 8px 0;">{escape(item['role'])} — {item['score']}% ({escape(item['readiness'])})</h2> 
              <p><strong>Matched Skills:</strong> {matched_str}</p>
              <p><strong>Missing Skills:</strong> {missing_str}</p>
              <p><strong>Roadmap:</strong> {roadmap_str}</p>
              <p><strong>Suggested Projects:</strong></p>
              <ul>{projects_html}</ul>
            </div>
            """
        )

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <title>Career Recommendation Report</title>
  <style>
    body {{ font-family: Arial, sans-serif; max-width: 820px; margin: 32px auto; padding: 0 16px; color: #1f2328; }}
    h1 {{ margin-bottom: 4px; }}
    .meta {{ color: #57606a; margin-bottom: 24px; }}
  </style>
</head>
<body>
  <h1>Resume Skill Analysis &amp; Career Report</h1>
  <div class="meta">Pages Analyzed: {page_count}</div>
  {''.join(cards)}
</body>
</html>"""
EOF
(venv) pragyanshukla@Pragyans-MacBook-Air resume_project % >....                                                        
              <h2 style="margin:0 0 8px 0;">{escape(item['role'])} — {item['score']}% ({escape(item['readiness'])})</h2> 
              <p><strong>Matched Skills:</strong> {matched_str}</p>
              <p><strong>Missing Skills:</strong> {missing_str}</p>
              <p><strong>Roadmap:</strong> {roadmap_str}</p>
              <p><strong>Suggested Projects:</strong></p>
              <ul>{projects_html}</ul>
            </div>
            """
        )

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <title>Career Recommendation Report</title>
  <style>
    body {{ font-family: Arial, sans-serif; max-width: 820px; margin: 32px auto; padding: 0 16px; color: #1f2328; }}
    h1 {{ margin-bottom: 4px; }}
    .meta {{ color: #57606a; margin-bottom: 24px; }}
  </style>
</head>
<body>
  <h1>Resume Skill Analysis &amp; Career Report</h1>
  <div class="meta">Pages Analyzed: {page_count}</div>
  {''.join(cards)}
</body>
</html>"""
EOF
(venv) pragyanshukla@Pragyans-MacBook-Air resume_project % >....                                                        
        )

        job_cards = build_job_links(top_match, preferred_location)
        for card in job_cards:
            with st.container(border=True):
                st.markdown(f"### {card['title']}")
                st.caption(f"Search keywords: `{card['query']}` • Location: `{card['location']}`")
                btn_cols = st.columns(len(card["links"]))
                for idx, (platform, url) in enumerate(card["links"].items()):
                    btn_cols[idx].link_button(f"Open on {platform}", url, width="stretch")

    with tab_audit:
        st.subheader("Section & Profile Completeness")
        sec_cols = st.columns(4)
        for idx, (sec_name, present) in enumerate(audit["sections"].items()):
            sec_cols[idx].metric(sec_name, "Present" if present else "Missing")

        link_status = (
            f"GitHub: {'Yes' if audit['has_github'] else 'No'} | "
            f"LinkedIn: {'Yes' if audit['has_linkedin'] else 'No'} | "
            f"Email: {'Yes' if audit['has_email'] else 'No'}"
        )
        st.write("**Contact & Portfolio Signals:**", link_status)

        if audit["tips"]:
            st.subheader("Actionable Resume Improvements")
            for tip in audit["tips"]:
                st.write(f"- {tip}")
        else:
heredoc> streamlit run app.py
heredoc>  
(venv) pragyanshukla@Pragyans-MacBook-Air resume_project % 
(venv) pragyanshukla@Pragyans-MacBook-Air resume_project % python3 -c 'from pathlib import Path; Path("recommender.py").write_text("from html import escape\nimport re\nfrom typing import Optional\nfrom urllib.parse import quote_plus\n\ndef _term_in_text(term: str, normalized_text: str) -> bool:\n    t = term.lower().strip()\n    return re.search(rf\"(?<![a-z0-9+#.]){re.escape(t)}(?![a-z0-9+#.])\", normalized_text) is not None if t else False\n\ndef skill_present(skill: str, normalized_text: str, aliases: Optional[dict] = None) -> bool:\n    cands = [skill] + (aliases.get(skill.lower().strip(), []) if aliases else [])\n    return any(_term_in_text(x, normalized_text) for x in cands)\n\ndef readiness_label(score: float) -> str:\n    return \"Strong Fit\" if score >= 70 else (\"Developing Fit\" if score >= 40 else \"Early Exploration\")\n\ndef analyze_resume(normalized_text: str, roles_config: dict, aliases: Optional[dict] = None) -> list[dict]:\n    out = []\n    for role_name, info in roles_config.items():\n        skills = info[\"skills\"]\n        matched = [s for s in skills if skill_present(s, normalized_text, aliases)]\n        missing = [s for s in skills if s not in matched]\n        score = round((len(matched) / len(skills)) * 100, 1) if skills else 0.0\n        out.append({\"role\": role_name, \"score\": score, \"readiness\": readiness_label(score), \"matched\": matched, \"missing\": missing, \"priority_skills\": missing[:3], \"search_titles\": info.get(\"search_titles\", [role_name]), \"roadmap\": info[\"roadmap\"], \"projects\": info[\"projects\"]})\n    out.sort(key=lambda x: x[\"score\"], reverse=True)\n    return out\n\ndef build_job_links(top_role_result: dict, location: str = \"India\") -> list[dict]:\n    loc = location.strip() or \"India\"\n    phrase = \" \".join(top_role_result.get(\"matched\", [])[:3])\n    cards = []\n    for title in top_role_result.get(\"search_titles\", [top_role_result[\"role\"]]):\n        q = f\"{title} {phrase}\".strip()\n        slug = re.sub(r\"[^a-z0-9]+\", \"-\", title.lower()).strip(\"-\")\n        cards.append({\"title\": title, \"query\": q, \"location\": loc, \"links\": {\"LinkedIn Jobs\": f\"https://www.linkedin.com/jobs/search/?keywords={quote_plus(q)}&location={quote_plus(loc)}\", \"Indeed India\": f\"https://in.indeed.com/jobs?q={quote_plus(q)}&l={quote_plus(loc)}\", \"Naukri\": f\"https://www.naukri.com/{slug}-jobs\", \"Internshala\": f\"https://internshala.com/internships/keywords-{quote_plus(title)}/\"}})\n    return cards\n\ndef analyze_job_description(resume_text: str, jd_text: str, all_skills: list[str], aliases: Optional[dict] = None) -> dict:\n    jd_l = jd_text.lower()\n    jd_s = [s for s in all_skills if skill_present(s, jd_l, aliases)]\n    m = [s for s in jd_s if skill_present(s, resume_text, aliases)]\n    return {\"jd_skills\": jd_s, \"matched\": m, \"missing\": [s for s in jd_s if s not in m], \"score\": round((len(m) / len(jd_s)) * 100, 1) if jd_s else 0.0}\n\ndef build_report_markdown(results: list[dict], page_count: int) -> str:\n    lines = [\"# Resume Skill Analysis & Career Report\", f\"- **Pages Analyzed:** {page_count}\", \"\"]\n    for r in results:\n        lines += [f\"## {r[\x27role\x27]} —
quote> 
(venv) pragyanshukla@Pragyans-MacBook-Air resume_project % >....                                                        
        lines.append(f"- **Next Steps:** {item['roadmap']}")
        for proj in item["projects"]:
            lines.append(f"  - Project idea: {proj}")
        lines.append("")
    return "\n".join(lines)


def build_report_html(results: list[dict], page_count: int) -> str:
    cards = []
    for item in results:
        matched_str = escape(", ".join(item["matched"]) if item["matched"] else "None detected")
        missing_str = escape(", ".join(item["missing"]) if item["missing"] else "All listed skills found!")
        roadmap_str = escape(item["roadmap"])
        projects_html = "".join(f"<li>{escape(p)}</li>" for p in item["projects"])
        cards.append(
            f'<div style="border:1px solid #d0d7de;border-radius:10px;padding:16px;margin-bottom:16px;">'
            f'<h2>{escape(item["role"])} — {item["score"]}% ({escape(item["readiness"])})</h2>'
            f'<p><strong>Matched Skills:</strong> {matched_str}</p>'
            f'<p><strong>Missing Skills:</strong> {missing_str}</p>'
            f'<p><strong>Roadmap:</strong> {roadmap_str}</p>'
            f'<ul>{projects_html}</ul></div>'
        )
    return (
        f'<!DOCTYPE html><html><head><meta charset="utf-8"><title>Career Report</title></head>'
        f'<body style="font-family:Arial,sans-serif;max-width:820px;margin:32px auto;padding:0 16px;">'
        f'<h1>Resume Skill Analysis &amp; Career Report</h1>'
        f'<p>Pages Analyzed: {page_count}</p>{"".join(cards)}</body></html>'
    )
EOF
(venv) pragyanshukla@Pragyans-MacBook-Air resume_project % >....                                                        
                st.progress(min(max(jd_res["score"] / 100.0, 0.0), 1.0))
                st.write("**Matched JD skills:**", ", ".join(jd_res["matched"]) if jd_res["matched"] else "None")
                st.write("**Missing JD skills:**", ", ".join(jd_res["missing"]) if jd_res["missing"] else "None")
            else:
                st.info("No tracked skills were detected in the pasted job description.")
        else:
            st.info("Paste a job description in the sidebar to see how well your resume aligns with a specific posting.")

    st.divider()
    dl1, dl2 = st.columns(2)
    with dl1:
        st.download_button(
            label="⬇️ Download Report (.md)",
            data=build_report_markdown(results, page_count),
            file_name="career_recommendation_report.md",
            mime="text/markdown",
            width="stretch",
        )
    with dl2:
        st.download_button(
            label="⬇️ Download Printable Report (.html)",
            data=build_report_html(results, page_count),
            file_name="career_recommendation_report.html",
            mime="text/html",
            width="stretch",
        )
EOF
streamlit run app.py

  You can now view your Streamlit app in your browser.

  Local URL: http://localhost:8501
  Network URL: http://10.181.30.86:8501

  For better performance, install the Watchdog module:

  $ xcode-select --install
  $ pip install watchdog
            
Ignoring wrong pointing object 8 0 (offset 0)
Ignoring wrong pointing object 22 0 (offset 0)
Ignoring wrong pointing object 23 0 (offset 0)
^C  Stopping...
(venv) pragyanshukla@Pragyans-MacBook-Air resume_project % git add app.py roles_data.py pdf_parser.py recommender.py
git commit -m "Save SkillMatch dashboard, job links tab, resume audit, and HTML report"
git push
fatal: not a git repository (or any of the parent directories): .git
fatal: not a git repository (or any of the parent directories): .git
fatal: not a git repository (or any of the parent directories): .git
(venv) pragyanshukla@Pragyans-MacBook-Air resume_project % cat << 'EOF' > requirements.txt
streamlit
pypdf
EOF

git init
git branch -M main
git remote add origin https://github.com/pragyanshukla0007-ui/resume-career-recommender.git
git add app.py roles_data.py pdf_parser.py recommender.py requirements.txt
git commit -m "Save SkillMatch dashboard, job links tab, resume audit, and HTML report"
git push -u origin main
Initialized empty Git repository in /Users/pragyanshukla/resume_project/.git/
[main (root-commit) 2d2e32c] Save SkillMatch dashboard, job links tab, resume audit, and HTML report
 5 files changed, 447 insertions(+)
 create mode 100644 app.py
 create mode 100644 pdf_parser.py
 create mode 100644 recommender.py
 create mode 100644 requirements.txt
 create mode 100644 roles_data.py
Username for 'https://github.com': pragyanshukla0007-ui
Password for 'https://pragyanshukla0007-ui@github.com': 
remote: invalid credentials
fatal: Authentication failed for 'https://github.com/pragyanshukla0007-ui/resume-career-recommender.git/'
(venv) pragyanshukla@Pragyans-MacBook-Air resume_project % streamlit run app.py

  You can now view your Streamlit app in your browser.

  Local URL: http://localhost:8501
  Network URL: http://10.181.30.86:8501

  For better performance, install the Watchdog module:

  $ xcode-select --install
  $ pip install watchdog
            
Ignoring wrong pointing object 8 0 (offset 0)
Ignoring wrong pointing object 22 0 (offset 0)
Ignoring wrong pointing object 23 0 (offset 0)
Ignoring wrong pointing object 8 0 (offset 0)
Ignoring wrong pointing object 22 0 (offset 0)
Ignoring wrong pointing object 23 0 (offset 0)
         
