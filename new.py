from docx import Document
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_PARAGRAPH_ALIGNMENT

# Create a new Word document
doc = Document()

# ---------- HEADER ----------
name = doc.add_paragraph("VENGADESAN ELANGOVAN")
name.runs[0].bold = True
name.runs[0].font.size = Pt(16)
name.alignment = WD_PARAGRAPH_ALIGNMENT.LEFT

title = doc.add_paragraph("Aspiring Data Analyst")
title.runs[0].font.size = Pt(12)
title.runs[0].font.color.rgb = RGBColor(0, 102, 204)

contact = doc.add_paragraph(
    "📞 +91 6385229046   ✉️ V997699@gmial.com\n"
    "🌐 GitHub: github.com/Vengadesanelangovan   LinkedIn: www.linkedin.com/in/vengadesan-elangovan\n"
    "📍 Tamil Nadu, India"
)
contact.alignment = WD_PARAGRAPH_ALIGNMENT.LEFT

doc.add_paragraph("")

# ---------- SUMMARY ----------
doc.add_paragraph("SUMMARY", style="Heading 2")
summary = (
    "Motivated Computer Science graduate with a strong interest in Data Analytics. "
    "Skilled in Python, SQL, Excel, and data visualization tools like Power BI and Tableau. "
    "Passionate about using data-driven insights to solve real-world problems. "
    "Seeking an entry-level Data Analyst role to apply analytical and problem-solving skills."
)
doc.add_paragraph(summary)

# ---------- EDUCATION ----------
doc.add_paragraph("EDUCATION", style="Heading 2")
edu = doc.add_paragraph()
edu.add_run("B.E. Computer Science Engineering – Tagore Institute of Engineering and Technology ").bold = True
edu.add_run("(2021 – 2025)")

# ---------- SKILLS ----------
doc.add_paragraph("SKILLS", style="Heading 2")
doc.add_paragraph(
    "• Programming: Python, SQL\n"
    "• Tools: Excel, Power BI, Tableau\n"
    "• Data Handling: Data Cleaning, Data Visualization, Basic Machine Learning\n"
    "• Soft Skills: Problem-Solving, Communication, Teamwork"
)

# ---------- PROJECTS ----------
doc.add_paragraph("PROJECTS", style="Heading 2")

p1 = doc.add_paragraph()
p1.add_run("Data Visualization Dashboard ").bold = True
p1.add_run(" – Developed an interactive dashboard to visualize business KPIs using Power BI. ")
p1.add_run("GitHub: github.com/Vengadesanelangovan/Data-Visualization-Dashboard")

p2 = doc.add_paragraph()
p2.add_run("Fraud Detection System ").bold = True
p2.add_run(" – Built a machine learning model using Python to detect fraudulent transactions with improved accuracy.")

p3 = doc.add_paragraph()
p3.add_run("Movie Recommendation System ").bold = True
p3.add_run(" – Designed a recommendation system using Python and collaborative filtering techniques.")

# ---------- CERTIFICATIONS ----------
doc.add_paragraph("CERTIFICATIONS", style="Heading 2")
doc.add_paragraph(
    "• Python for Data Science – Coursera\n"
    "• SQL for Data Analysis – Udemy\n"
    "• Power BI for Beginners – Simplilearn"
)

# Save document
file_path = "/mnt/data/Vengadesan_Resume_ATS.docx"
doc.save(file_path)

file_path
