import os
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable, KeepTogether
)

def create_resume(output_path):
    # Page setup - 0.28 inch top/bottom margins for full page utilization
    doc = SimpleDocTemplate(
        output_path,
        pagesize=letter,
        leftMargin=0.35 * inch,
        rightMargin=0.35 * inch,
        topMargin=0.28 * inch,
        bottomMargin=0.28 * inch
    )

    styles = getSampleStyleSheet()
    
    # Custom Palette
    PRIMARY = colors.HexColor("#0B2545")    # Deep Navy
    SECONDARY = colors.HexColor("#134074")  # Slate Blue
    TEXT_DARK = colors.HexColor("#1D2D44")  # Dark Charcoal
    TEXT_MUTED = colors.HexColor("#4A5568") # Muted Gray
    LINE_COLOR = colors.HexColor("#CBD5E1") # Light Gray Border

    # Typography Styles
    name_style = ParagraphStyle(
        'NameStyle',
        fontName='Helvetica-Bold',
        fontSize=19.5,
        leading=21.5,
        textColor=PRIMARY,
        alignment=1, # Center
        spaceAfter=1.5
    )

    title_style = ParagraphStyle(
        'TitleStyle',
        fontName='Helvetica-Bold',
        fontSize=10.2,
        leading=11.8,
        textColor=SECONDARY,
        alignment=1,
        spaceAfter=3.5
    )

    contact_style = ParagraphStyle(
        'ContactStyle',
        fontName='Helvetica',
        fontSize=8.3,
        leading=10.8,
        textColor=TEXT_MUTED,
        alignment=1,
        spaceAfter=5
    )

    section_heading = ParagraphStyle(
        'SectionHeading',
        fontName='Helvetica-Bold',
        fontSize=10.0,
        leading=11.8,
        textColor=PRIMARY,
        spaceBefore=3.5,
        spaceAfter=1.5
    )

    body_style = ParagraphStyle(
        'BodyStyle',
        fontName='Helvetica',
        fontSize=8.3,
        leading=10.8,
        textColor=TEXT_DARK,
        spaceAfter=1
    )

    job_title_style = ParagraphStyle(
        'JobTitle',
        fontName='Helvetica-Bold',
        fontSize=8.8,
        leading=10.8,
        textColor=PRIMARY
    )

    date_style = ParagraphStyle(
        'DateStyle',
        fontName='Helvetica-Bold',
        fontSize=8.3,
        leading=10.8,
        textColor=SECONDARY,
        alignment=2 # Right
    )

    bullet_style = ParagraphStyle(
        'BulletStyle',
        fontName='Helvetica',
        fontSize=8.1,
        leading=10.3,
        textColor=TEXT_DARK,
        leftIndent=9,
        firstLineIndent=-6,
        spaceAfter=1.2
    )

    skill_label_style = ParagraphStyle(
        'SkillLabel',
        fontName='Helvetica-Bold',
        fontSize=8.1,
        leading=10.3,
        textColor=PRIMARY
    )

    skill_val_style = ParagraphStyle(
        'SkillVal',
        fontName='Helvetica',
        fontSize=8.1,
        leading=10.3,
        textColor=TEXT_DARK
    )

    story = []

    # 1. HEADER
    story.append(Paragraph("Ananya Gulati", name_style))
    story.append(Paragraph("PRINCIPAL SOFTWARE ENGINEER", title_style))
    contact_text = "Navi Mumbai, India &nbsp;|&nbsp; +91 8574564055 &nbsp;|&nbsp; ananya97.mail@gmail.com &nbsp;|&nbsp; ananyagulati.me &nbsp;|&nbsp; github.com/ananya-gulati &nbsp;|&nbsp; linkedin.com/in/ananya-gulati"
    story.append(Paragraph(contact_text, contact_style))

    # Helper function for section headings with HR
    def add_section_header(title):
        story.append(Paragraph(title.upper(), section_heading))
        story.append(HRFlowable(width="100%", thickness=0.65, color=LINE_COLOR, spaceBefore=0.5, spaceAfter=3))

    # 2. PROFESSIONAL SUMMARY
    add_section_header("Professional Summary")
    summary_text = (
        "Results-driven <b>Principal Software Engineer</b> with 6+ years of expertise designing high-performance backend systems and modular "
        "low-code Angular architectures. <b>AI-First software engineer</b> actively orchestrating autonomous developer agents and LLM scripts to "
        "accelerate feature design, framework migrations (Angular 8 to 20), logging audits, and system diagnostics. Proven record of scaling "
        "ingestion architectures and delivering configurable enterprise plugins across 20+ teams."
    )
    story.append(Paragraph(summary_text, body_style))

    # 3. PROFESSIONAL EXPERIENCE
    add_section_header("Professional Experience")

    # Helper for job headers
    def make_job_header(company, role, dates):
        t_data = [[
            Paragraph(f"<b>{company}</b> &mdash; <i>{role}</i>", job_title_style),
            Paragraph(dates, date_style)
        ]]
        t = Table(t_data, colWidths=[5.5*inch, 2.1*inch])
        t.setStyle(TableStyle([
            ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
            ('LEFTPADDING', (0,0), (-1,-1), 0),
            ('RIGHTPADDING', (0,0), (-1,-1), 0),
            ('TOPPADDING', (0,0), (-1,-1), 0),
            ('BOTTOMPADDING', (0,0), (-1,-1), 0.5),
        ]))
        return t

    # Job 1: Principal SE
    story.append(make_job_header("GEP Worldwide", "Principal Software Engineer", "January 2026 &ndash; Present"))
    pse_bullets = [
        "Lead technical schema creation and execution design for complex, configurable enterprise application modules, boosting framework reusability.",
        "Orchestrated <b>Agentic AI-assisted framework migration from Angular 8 to Angular 20</b> across enterprise plugins, modernizing frontend architectures.",
        "Integrate agentic AI developer workflows into daily sprint routines, boosting debugging iterations and custom scripting velocity by <b>35%</b>.",
        "Design and deploy a unified local dev environment integrating distributed repos & build configs, accelerating feature delivery speed by <b>50%+</b>."
    ]
    for b in pse_bullets:
        story.append(Paragraph(f"&bull; {b}", bullet_style))

    # Job 2: Senior SE
    story.append(make_job_header("GEP Worldwide", "Senior Software Engineer", "July 2022 &ndash; December 2025"))
    sse_bullets = [
        "Architected and scaled <b>5+ core microservices</b> handling client transactions, driving end-to-end API definitions and legacy refactoring.",
        "Built a super-configurable <b>Card Host Manager Angular plugin</b> (supporting card scrolling, wrapping, & dynamic card injection) adopted by <b>20+ teams</b>.",
        "Engineered interdependent Angular plugins with cross-plugin event messaging & <b>AG Grid</b> integration; diagnosed and resolved critical app memory leaks.",
        "Improved inbound request processing speed by <b>10x</b> through staging logic optimizations and adoption of bulk processing design patterns.",
        "Developed Azure Databricks native ETL pipeline processing <b>150M+ raw time-series data points</b> from CSV files into MongoDB.",
        "Orchestrated large-scale data migration of <b>3M+ records</b> in MongoDB via Python on Databricks with <b>100% data integrity</b>.",
        "Coordinated cross-functional teams to resolve <b>30+ critical/blocker production incidents</b> with minimal business disruption."
    ]
    for b in sse_bullets:
        story.append(Paragraph(f"&bull; {b}", bullet_style))

    # Job 3: SE
    story.append(make_job_header("GEP Worldwide", "Software Engineer", "July 2020 &ndash; July 2022"))
    se_bullets = [
        "Engineered dynamic database-driven HTTP execution services, reducing dev turnaround time by <b>30%</b> and boosting core configurability by <b>20%</b>.",
        "Developed reusable, responsive <b>Angular plugins tailored for low-code platform architectures</b>, ensuring high UI reusability across enterprise modules.",
        "Designed modular object validation engines, cross-app notification frameworks, and reusable workflow plugins, saving <b>15+ hours weekly</b>."
    ]
    for b in se_bullets:
        story.append(Paragraph(f"&bull; {b}", bullet_style))

    # Job 4: Research Intern
    story.append(make_job_header("Illinois Institute of Technology", "Research Intern (Chicago, USA)", "May 2019 &ndash; July 2019"))
    intern_bullets = [
        "Cleaned and mapped gigabytes of tabular genetic dataset using Python (Pandas & NumPy) to identify candidate chemical compounds for Alzheimer's therapeutics.",
        "Designed statistical regression models to evaluate chemical compound efficacy, significantly reducing compound shortlisting time."
    ]
    for b in intern_bullets:
        story.append(Paragraph(f"&bull; {b}", bullet_style))

    # 4. TECHNICAL SKILLS
    add_section_header("Technical Skills")
    skills_data = [
        [Paragraph("<b>Languages:</b>", skill_label_style), Paragraph("C# / .NET, TypeScript, JavaScript, Python, C++, Java, SQL, HTML5 / CSS3", skill_val_style)],
        [Paragraph("<b>Frontend & Frameworks:</b>", skill_label_style), Paragraph("Angular (v8&ndash;v20), AG Grid, Low-Code Plugin Architectures, Micro-Frontends, React Native", skill_val_style)],
        [Paragraph("<b>Backend & Systems:</b>", skill_label_style), Paragraph(".NET Core, Node.js, Express, Microservices, RESTful APIs, Camunda, OOP Design", skill_val_style)],
        [Paragraph("<b>Databases & Tools:</b>", skill_label_style), Paragraph("MongoDB, Elasticsearch, Azure, Azure Databricks, SQL Server, Git / GitHub, MySQL", skill_val_style)],
        [Paragraph("<b>Methodologies:</b>", skill_label_style), Paragraph("Architecture Design, Performance Optimization, Memory Leak Debugging, Agile/Scrum, Code Review", skill_val_style)]
    ]
    skills_table = Table(skills_data, colWidths=[1.5*inch, 6.1*inch])
    skills_table.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('LEFTPADDING', (0,0), (-1,-1), 0),
        ('RIGHTPADDING', (0,0), (-1,-1), 0),
        ('TOPPADDING', (0,0), (-1,-1), 0.3),
        ('BOTTOMPADDING', (0,0), (-1,-1), 0.3),
    ]))
    story.append(skills_table)

    # 5. EDUCATION
    add_section_header("Education")
    edu_table_data = [[
        Paragraph("<b>Birla Institute of Technology, Mesra</b> &mdash; <i>Bachelor of Engineering in Information Technology</i> (CGPA: <b>7.78 / 10.00</b>)", body_style),
        Paragraph("2016 &ndash; 2020", date_style)
    ]]
    edu_table = Table(edu_table_data, colWidths=[6.0*inch, 1.6*inch])
    edu_table.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('LEFTPADDING', (0,0), (-1,-1), 0),
        ('RIGHTPADDING', (0,0), (-1,-1), 0),
        ('TOPPADDING', (0,0), (-1,-1), 0),
        ('BOTTOMPADDING', (0,0), (-1,-1), 0),
    ]))
    story.append(edu_table)

    # 6. SELECTED PROJECTS
    add_section_header("Selected Projects")
    story.append(Paragraph("<b>Time Series Forecasting Application</b>", job_title_style))
    story.append(Paragraph("&bull; Developed and scaled a super-configurable forecasting engine for buyer-supplier stock movements, implementing core components for large time-series datasets.", bullet_style))

    story.append(Paragraph("<b>Quality Management & Low-Code Angular Platform</b>", job_title_style))
    story.append(Paragraph("&bull; Designed an enterprise low-code evaluation system enabling modular supplier-level quality evaluations and plugin card managers, reducing buyer review overhead.", bullet_style))

    # 7. HONORS & AWARDS
    add_section_header("Honors & Awards")
    awards_data = [
        [
            Paragraph("&bull; <b>GEP Achiever Award:</b> Awarded for core values, initiative, and exceptional impact (Q2 2026).", bullet_style),
            Paragraph("&bull; <b>GEP Change Agent:</b> Awarded for driving architecture optimizations (2020).", bullet_style)
        ],
        [
            Paragraph("&bull; <b>GEP Catalyst Award:</b> Critical POC using new tech in record time (Q3 2025).", bullet_style),
            Paragraph("&bull; <b>Smart India Hackathon Finalist:</b> National team finalist in software (2019).", bullet_style)
        ],
        [
            Paragraph("&bull; <b>GEP SPOT Recognition:</b> Awarded for ownership & platform delivery (2021).", bullet_style),
            Paragraph("&bull; <b>National Talent Search Scholar (NCERT):</b> Govt. of India scholarship (2014).", bullet_style)
        ]
    ]
    t_awards = Table(awards_data, colWidths=[3.9*inch, 3.7*inch])
    t_awards.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('LEFTPADDING', (0,0), (-1,-1), 0),
        ('RIGHTPADDING', (0,0), (-1,-1), 0),
        ('TOPPADDING', (0,0), (-1,-1), 0),
        ('BOTTOMPADDING', (0,0), (-1,-1), 0),
    ]))
    story.append(t_awards)

    doc.build(story)
    print("PDF build successful!")

if __name__ == "__main__":
    create_resume("/Users/ananyagulati/projects/my-resume/Ananya_Gulati_Resume.pdf")
