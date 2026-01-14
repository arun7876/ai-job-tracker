import io
from PyPDF2 import PdfReader


def analyze_resume(jd, resume_file):
    """Analyze the resume PDF against the job description.

    Returns a dict: {"score": int, "missing_skills": [str,...]}
    Raises ValueError for expected client errors.
    """
    if not jd or not jd.strip():
        raise ValueError("Job description is required")
    if resume_file is None:
        raise ValueError("Resume file is required")

    # Read bytes safely from the uploaded file
    try:
        # Flask's FileStorage provides .read(); ensure we read bytes
        file_bytes = resume_file.read()
        if not file_bytes:
            raise ValueError("Empty resume file")

        reader = PdfReader(io.BytesIO(file_bytes))
    except ValueError:
        raise
    except Exception as e:
        raise ValueError(f"Failed to read PDF file: {e}")

    # Extract text from pages; guard against pages that return None
    texts = []
    for page in reader.pages:
        text = page.extract_text() or ""
        texts.append(text)

    resume_text = " ".join(texts)

    jd_words = set(jd.lower().split())
    resume_words = set(resume_text.lower().split())

    if not jd_words:
        score = 0
    else:
        matched = jd_words & resume_words
        score = int((len(matched) / len(jd_words)) * 100)

    missing = list(jd_words - resume_words)[:10]

    return {"score": score, "missing_skills": missing}
