
from database import get_db_connection

conn = get_db_connection()

count = conn.execute(
    "SELECT COUNT(*) FROM schemes"
).fetchone()[0]

if count == 0:

    schemes = [
        (
            "Post Matric Scholarship",
            "education",
            "Scholarship support for eligible students pursuing post-matric education.",
            "This scholarship helps eligible students continue their education after matriculation.",
            "Financial assistance for eligible educational expenses.",
            "Eligibility depends on the specific scholarship, category, income and course requirements.",
            "Aadhaar Card | Income Certificate | Caste Certificate (if applicable) | Previous Year Marksheet | Admission Proof",
            "Check the applicable scholarship on the official portal and follow its application instructions.",
            "https://mahadbt.maharashtra.gov.in/"
        ),
        (
            "PM-KISAN Samman Nidhi",
            "farmer",
            "An income support scheme for eligible farmer families.",
            "PM-KISAN provides financial support to eligible landholding farmer families.",
            "Financial assistance of up to Rs. 6,000 per year, subject to scheme rules.",
            "Eligible landholding farmer families, subject to exclusion criteria.",
            "Aadhaar Card | Land Records | Bank Account Details",
            "Register and check eligibility through the official PM-KISAN portal.",
            "https://pmkisan.gov.in/"
        ),
        (
            "Women Welfare Schemes",
            "women",
            "Information about government welfare schemes for women.",
            "This is a category page for exploring different women-focused government schemes.",
            "Benefits vary depending on the individual scheme.",
            "Eligibility varies by scheme.",
            "Aadhaar Card | Address Proof | Income Certificate (if required)",
            "Select an individual scheme and follow its official application process.",
            "https://www.india.gov.in/"
        ),
        (
            "Social Welfare Schemes",
            "social",
            "Information about government social welfare schemes.",
            "This is a category page for exploring different social welfare schemes.",
            "Benefits vary depending on the individual scheme.",
            "Eligibility varies by scheme.",
            "Aadhaar Card | Address Proof | Income Certificate (if required)",
            "Select an individual scheme and follow its official application process.",
            "https://www.india.gov.in/"
        )
    ]

    conn.executemany("""
        INSERT INTO schemes
        (name, category, description, about, benefits,
         eligibility, documents, application_process, official_url)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, schemes)

    conn.commit()
    print("4 Scheme Records Added Successfully!")

else:
    print("Scheme data already exists. No duplicate records added.")

conn.close()
