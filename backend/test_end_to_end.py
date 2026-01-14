import requests
from PyPDF2 import PdfWriter

# create a minimal PDF
pdf_path = 'sample_test.pdf'
writer = PdfWriter()
writer.add_blank_page(width=200, height=200)
with open(pdf_path, 'wb') as f:
    writer.write(f)

url = 'http://127.0.0.1:5000/analyze'
files = {'resume': open(pdf_path, 'rb')}
data = {'job_description': 'python developer engineer'}

resp = requests.post(url, files=files, data=data)
print('status:', resp.status_code)
try:
    print('json:', resp.json())
except Exception:
    print('text:', resp.text)