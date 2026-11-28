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


def audit_resume_structure(normalized_text: str, page_count: int) -> dict:
    """Check key resume sections, contact links, and text volume."""
    words = normalized_text.split()
    word_count = len(words)

    sections = {
        "Education": bool(re.search(r"\b(education|b\.?c\.?a|b\.?tech|degree|university|college)\b", normalized_text)),
        "Skills": bool(re.search(r"\b(skills|technical skills|core competencies|tech stack)\b", normalized_text)),
        "Projects": bool(re.search(r"\b(projects|academic projects|capstone)\b", normalized_text)),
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
