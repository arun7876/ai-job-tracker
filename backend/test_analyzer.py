from utils.resume_analyzer import analyze_resume

class DummyFile:
    def __init__(self, b):
        self._b = b
    def read(self):
        return self._b

# test missing jd
try:
    analyze_resume("", DummyFile(b"%PDF-1.4"))
except Exception as e:
    print("missing jd:", type(e).__name__, e)

# test missing file
try:
    analyze_resume("engineer", None)
except Exception as e:
    print("missing file:", type(e).__name__, e)

# test empty file
try:
    analyze_resume("engineer", DummyFile(b""))
except Exception as e:
    print("empty file:", type(e).__name__, e)

# test non-pdf bytes
try:
    analyze_resume("engineer", DummyFile(b"not a pdf"))
except Exception as e:
    print("bad pdf:", type(e).__name__, e)