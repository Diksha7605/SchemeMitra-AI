
import os
import sqlite3

from io import BytesIO
from pypdf import PdfReader
from flask import Flask, render_template, request, redirect, url_for, session, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
from database import get_db_connection, create_tables
from dotenv import load_dotenv
from google import genai

# Load API key from .env file
load_dotenv()

app = Flask(__name__)
app.secret_key = "schememitra_secret_key_2026"

# Create database tables
create_tables()


# ---------------------------------
# HOME PAGE
# ---------------------------------

@app.route("/")
def home():
    return render_template("index.html")


# ---------------------------------
# LOGIN
# ---------------------------------

@app.route("/login", methods=["GET", "POST"])
@app.route("/login.html", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        conn = get_db_connection()

        user = conn.execute(
            "SELECT * FROM users WHERE email = ?",
            (email,)
        ).fetchone()

        conn.close()

        if user and check_password_hash(user["password"], password):
            session.clear()
            session["user_id"] = user["id"]
            session["user_name"] = user["name"]
            return redirect(url_for("dashboard"))

        return render_template(
            "login.html",
            error="Invalid email or password."
        )

    return render_template("login.html")

# ---------------------------------
# ADMIN LOGIN
# ---------------------------------

@app.route("/admin-login", methods=["GET", "POST"])
def admin_login():

    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        admin_username = os.getenv("ADMIN_USERNAME")
        admin_password = os.getenv("ADMIN_PASSWORD")

        if (
            admin_username
            and admin_password
            and username == admin_username
            and password == admin_password
        ):
            session.clear()
            session["is_admin"] = True
            return redirect(url_for("admin_dashboard"))

        return render_template(
            "admin_login.html",
            error="Invalid Admin Username or Password."
        )

    return render_template("admin_login.html")


# ---------------------------------
# ADMIN DASHBOARD
# ---------------------------------

@app.route("/admin")
def admin_dashboard():

    if session.get("is_admin") is not True:
        return redirect(url_for("admin_login"))

    conn = get_db_connection()

    users = conn.execute(
        "SELECT id, name, email, mobile FROM users ORDER BY id DESC"
    ).fetchall()

    conn.close()

    return render_template(
        "admin_dashboard.html",
        users=users
    )


# ---------------------------------
# ADMIN LOGOUT
# ---------------------------------

@app.route("/admin-logout")
def admin_logout():
    session.clear()
    return redirect(url_for("admin_login"))



# ---------------------------------
# DASHBOARD
# ---------------------------------


@app.route("/dashboard.html")
def dashboard():

    if "user_id" not in session:
        return redirect(url_for("login"))

    conn = get_db_connection()

    # Get saved user profile
    profile = conn.execute(
        "SELECT * FROM user_profiles WHERE user_id = ?",
        (session["user_id"],)
    ).fetchone()

    recommended_schemes = []

    if profile:

        # Get all available schemes
        all_schemes = conn.execute(
            "SELECT * FROM schemes ORDER BY id"
        ).fetchall()

        occupation = profile["occupation"].strip().lower()
        gender = profile["gender"].strip().lower()
        education = profile["education"].strip().lower()

        matching_categories = []

        # Student recommendation
        if occupation == "student":
            matching_categories.append("education")

        # Farmer recommendation
        if occupation == "farmer":
            matching_categories.append("farmer")

        # Women-focused scheme category
        if gender == "female":
            matching_categories.append("women")

        # Match schemes with user profile
        for scheme in all_schemes:
            if scheme["category"].strip().lower() in matching_categories:
                recommended_schemes.append(scheme)

    conn.close()

    return render_template(
        "dashboard.html",
        name=session["user_name"],
        profile=profile,
        recommended_schemes=recommended_schemes
    )

# ---------------------------------
# USER PROFILE
# ---------------------------------

@app.route("/profile", methods=["GET", "POST"])
@app.route("/profile.html", methods=["GET", "POST"])
def profile():

    if "user_id" not in session:
        return redirect(url_for("login"))

    conn = get_db_connection()

    if request.method == "POST":

        full_name = request.form.get("fullName", "").strip()
        age = request.form.get("age", "").strip()
        income = request.form.get("income", "").strip()
        education = request.form.get("education", "").strip()
        occupation = request.form.get("occupation", "").strip()
        state = request.form.get("state", "").strip()
        gender = request.form.get("gender", "").strip()
        category = request.form.get("category", "").strip()

        if not all([full_name, age, income, education,
                    occupation, state, gender, category]):
            conn.close()
            return render_template(
                "profile.html",
                error="Please fill all fields."
            )

        try:
            age = int(age)
            income = float(income)

            if age < 1 or age > 120 or income < 0:
                raise ValueError

        except ValueError:
            conn.close()
            return render_template(
                "profile.html",
                error="Please enter valid age and income."
            )

        conn.execute("""
            INSERT INTO user_profiles
            (user_id, full_name, age, income, education,
             occupation, state, gender, category)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)

            ON CONFLICT(user_id) DO UPDATE SET
                full_name = excluded.full_name,
                age = excluded.age,
                income = excluded.income,
                education = excluded.education,
                occupation = excluded.occupation,
                state = excluded.state,
                gender = excluded.gender,
                category = excluded.category
        """, (
            session["user_id"], full_name, age, income,
            education, occupation, state, gender, category
        ))

        conn.commit()
        conn.close()

        return render_template(
            "profile.html",
            success="Profile saved successfully!"
        )

    saved_profile = conn.execute(
        "SELECT * FROM user_profiles WHERE user_id = ?",
        (session["user_id"],)
    ).fetchone()

    conn.close()

    return render_template(
        "profile.html",
        profile=saved_profile
    )
# ---------------------------------
# ELIGIBILITY CHECKER
# ---------------------------------

@app.route("/eligibility.html", methods=["GET", "POST"])
def eligibility():

    if "user_id" not in session:
        return redirect(url_for("login"))

    conn = get_db_connection()

    profile = conn.execute(
        "SELECT * FROM user_profiles WHERE user_id = ?",
        (session["user_id"],)
    ).fetchone()

    scheme_list = conn.execute(
        "SELECT * FROM schemes ORDER BY id"
    ).fetchall()

    conn.close()

    # Display eligibility form
    if request.method == "GET":
        return render_template(
            "eligibility.html",
            profile=profile,
            schemes=scheme_list
        )

    # Get user details from submitted form
    try:
        age = int(request.form.get("age", ""))
        income = float(request.form.get("income", ""))

        education = request.form.get("education", "").strip()
        occupation = request.form.get("occupation", "").strip()
        state = request.form.get("state", "").strip()
        gender = request.form.get("gender", "").strip()
        category = request.form.get("category", "").strip()

        if not all([
            education, occupation, state, gender, category
        ]):
            raise ValueError

        if age < 1 or age > 120 or income < 0:
            raise ValueError

    except (ValueError, TypeError):
        return render_template(
            "eligibility.html",
            profile=profile,
            schemes=scheme_list,
            error="Please enter valid details."
        )
     
    # Save Eligibility Details in Database

    full_name = profile["full_name"] if profile else session["user_name"]

    save_conn = get_db_connection()

    save_conn.execute("""
        INSERT INTO user_profiles
        (user_id, full_name, age, income, education,
         occupation, state, gender, category)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)

        ON CONFLICT(user_id) DO UPDATE SET
            full_name = excluded.full_name,
            age = excluded.age,
            income = excluded.income,
            education = excluded.education,
            occupation = excluded.occupation,
            state = excluded.state,
            gender = excluded.gender,
            category = excluded.category
    """, (
        session["user_id"],
        full_name,
        age,
        income,
        education,
        occupation,
        state,
        gender,
        category
    ))

    save_conn.commit()
    save_conn.close()


    # Prepare user information
    user_data = {
        "age": age,
        "income": income,
        "education": education.lower(),
        "occupation": occupation.lower(),
        "state": state.lower(),
        "gender": gender.lower(),
        "category": category.lower()
    }

    eligibility_results = []

    # Check every scheme
    for scheme in scheme_list:

        scheme_name = scheme["name"]
        scheme_category = scheme["category"].strip().lower()

        status = "Verification Required"
        reasons = []

        # 1. Post Matric Scholarship
        if scheme_category == "education":

            if user_data["occupation"] != "student":
                status = "Not Eligible"
                reasons.append(
                    "This scholarship is intended for students."
                )
            else:
                reasons.append(
                    "Student condition matches."
                )
                reasons.append(
                    "Exact scholarship category, income limit "
                    "and course requirements need verification."
                )

        # 2. PM-KISAN and Farmer Schemes
        elif scheme_category == "farmer":

            if user_data["occupation"] != "farmer":
                status = "Not Eligible"
                reasons.append(
                    "This scheme is intended for eligible farmer families."
                )
            else:
                reasons.append(
                    "Farmer occupation condition matches."
                )
                reasons.append(
                    "Land ownership and exclusion criteria "
                    "must be verified."
                )

        # 3. Women Welfare Schemes
        elif scheme_category == "women":

            if user_data["gender"] != "female":
                status = "Not Eligible"
                reasons.append(
                    "This category contains women-focused schemes."
                )
            else:
                reasons.append(
                    "Gender condition matches."
                )
                reasons.append(
                    "Individual scheme conditions must be verified."
                )

        # 4. Social Welfare Schemes
        elif scheme_category == "social":

            reasons.append(
                "This is a general social welfare category."
            )
            reasons.append(
                "Specific scheme name and eligibility conditions "
                "must be checked."
            )

        # 5. Unknown scheme categories
        else:

            reasons.append(
                "Eligibility rules are not available "
                "for this scheme category."
            )

        eligibility_results.append({
            "name": scheme_name,
            "category": scheme["category"],
            "description": scheme["description"],
            "status": status,
            "reasons": reasons,
            "official_url": scheme["official_url"]
        })

    # Display results
    return render_template(
        "result.html",
        results=eligibility_results,
        user_data=user_data
    )

# ---------------------------------
# GOVERNMENT SCHEMES
# ---------------------------------

@app.route("/schemes")
@app.route("/schemes.html")
def schemes():

    if "user_id" not in session:
        return redirect(url_for("login"))

    conn = get_db_connection()

    scheme_list = conn.execute(
        "SELECT * FROM schemes ORDER BY id"
    ).fetchall()
    print("TOTAL SCHEMES:", len(scheme_list))

    conn.close()

    return render_template(
        "schemes.html",
        schemes=scheme_list
    )


# ---------------------------------
# GEMINI AI CHATBOT API
# ---------------------------------

@app.route("/ask-ai", methods=["POST"])
def ask_ai():

    if "user_id" not in session:
        return jsonify({
            "reply": "Please login to use the AI Assistant."
        }), 401

    data = request.get_json(silent=True) or {}
    question = data.get("question", "").strip()

    if not question:
        return jsonify({
            "reply": "Please enter your question."
        }), 400

    if len(question) > 2000:
        return jsonify({
            "reply": "Your question is too long. Please ask a shorter question."
        }), 400

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        return jsonify({
            "reply": "Gemini API key is missing. Please check your .env file."
        }), 500

    try:
        # Fetch schemes from SQLite database
        conn = get_db_connection()

        try:
            scheme_rows = conn.execute("""
                SELECT name, category, description, benefits,
                       eligibility, documents, application_process,
                       official_url
                FROM schemes
            """).fetchall()
        finally:
            conn.close()

        # Convert database records into readable text
        schemes_context = ""

        for scheme in scheme_rows:
            schemes_context += f"""
            Scheme Name: {scheme['name']}
            Category: {scheme['category']}
            Description: {scheme['description']}
            Benefits: {scheme['benefits']}
            Eligibility: {scheme['eligibility']}
            Documents: {scheme['documents']}
            Application Process: {scheme['application_process']}
            Official Website: {scheme['official_url']}
            -------------------------
            """

        if not schemes_context:
            schemes_context = "No schemes are currently available in the database."

        client = genai.Client(api_key=api_key)

        prompt = f"""
You are SchemeMitra AI, a helpful assistant for Indian
and Maharashtra government schemes.

Here is the scheme information from our project database:

{schemes_context}

Instructions:
1. First use the database information to answer questions
   about schemes available in the database.
2. Explain eligibility, benefits, documents and application
   process in simple language.
3. Answer in English, Hindi or Marathi according to the
   user's question.
4. Do not invent scheme details or government rules.
5. If a scheme is not available in the database, clearly
   tell the user that it is not currently listed in our database.
6. For information not present in the database, tell the user
   to verify it on the official government website.
7. Never claim that a user is eligible without checking
   all required conditions.

User question:
{question}
"""

        response = client.models.generate_content(
            model="gemini-3.8-flash",
            contents=prompt
        )

        answer = response.text

        if not answer:
            answer = "Sorry, I could not generate an answer. Please try again."

        return jsonify({
            "reply": answer
        })

    except Exception as e:
        print("SchemeMitra AI Error:", repr(e))
        return jsonify({
            "reply": "Sorry, the AI Assistant is temporarily unavailable. Please try again."
        }), 500

# ---------------------------------
# LOGOUT
# ---------------------------------

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("home"))


# ---------------------------------
# REGISTER
# ---------------------------------

@app.route("/register", methods=["GET", "POST"])
@app.route("/register.html", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        mobile = request.form.get("mobile", "").strip()
        password = request.form.get("password", "")
        confirm_password = request.form.get("confirm_password", "")

        if not all([name, email, mobile, password, confirm_password]):
            return render_template(
                "register.html",
                error="Please fill all fields."
            )

        if len(mobile) != 10 or not mobile.isdigit():
            return render_template(
                "register.html",
                error="Enter a valid 10-digit mobile number."
            )

        if password != confirm_password:
            return render_template(
                "register.html",
                error="Passwords do not match."
            )

        if len(password) < 6:
            return render_template(
                "register.html",
                error="Password must contain at least 6 characters."
            )

        hashed_password = generate_password_hash(password)

        conn = None

        try:
            conn = get_db_connection()

            conn.execute(
                """INSERT INTO users (name, email, mobile, password)
                   VALUES (?, ?, ?, ?)""",
                (name, email, mobile, hashed_password)
            )

            conn.commit()
            conn.close()

            return redirect(url_for("login", registered="success"))

        except sqlite3.IntegrityError:
            if conn:
                conn.close()

            return render_template(
                "register.html",
                error="This email is already registered. Please Login."
            )

    return render_template("register.html")

# ---------------------------------
# GR READER PAGE
# ---------------------------------

@app.route("/gr_reader")
@app.route("/gr_reader.html")
def gr_reader():

    if "user_id" not in session:
        return redirect(url_for("login"))

    return render_template("gr_reader.html")

# ---------------------------------
# GR COMPARISON PAGE
# ---------------------------------

@app.route("/comparison")
@app.route("/comparison.html")
def compare_gr_page():

    if "user_id" not in session:
        return redirect(url_for("login"))

    return render_template("comparison.html")


@app.route("/gap_analyzer")
@app.route("/gap_analyzer.html")
def gap_analyzer():
    if "user_id" not in session:
        return redirect(url_for("login"))

    conn = get_db_connection()

    schemes = conn.execute(
        "SELECT name FROM schemes ORDER BY name"
    ).fetchall()

    conn.close()

    return render_template(
        "gap_analyzer.html",
        schemes=schemes
    )
# ---------------------------------
# AI ELIGIBILITY GAP ANALYZER
# ---------------------------------

@app.route("/analyze_gap", methods=["POST"])
def analyze_gap():

    if "user_id" not in session:
        return jsonify({
            "error": "Please login first."
        }), 401

    data = request.get_json(silent=True) or {}

    name = data.get("name", "").strip()
    scheme_name = data.get("scheme", "").strip()
    age = data.get("age")
    income = data.get("income")
    education = data.get("education", "").strip()
    occupation = data.get("occupation", "").strip()
    category = data.get("category", "").strip()
    state = data.get("state", "").strip()

    if not all([
        name, scheme_name, age is not None,
        income is not None, education,
        occupation, category, state
    ]):
        return jsonify({
            "error": "Please provide all required details."
        }), 400

    try:
        age = int(age)
        income = float(income)

        if age < 1 or age > 120 or income < 0:
            raise ValueError("Invalid age or income.")

    except (ValueError, TypeError):
        return jsonify({
            "error": "Please enter valid age and income."
        }), 400

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        return jsonify({
            "error": "Gemini API key is missing."
        }), 500

    try:
        conn = get_db_connection()

        try:
            scheme = conn.execute("""
                SELECT name, category, description, benefits,
                       eligibility, documents, application_process,
                       official_url
                FROM schemes
                WHERE LOWER(name) = LOWER(?)
                   OR LOWER(category) = LOWER(?)
                LIMIT 1
            """, (scheme_name, scheme_name)).fetchone()

        finally:
            conn.close()

        if not scheme:
            return jsonify({
                "error": "This scheme is not available in our database. Please select a scheme available in the database."
            }), 404

        scheme_context = f"""
Scheme Name: {scheme['name']}
Category: {scheme['category']}
Description: {scheme['description']}
Benefits: {scheme['benefits']}
Eligibility Rules: {scheme['eligibility']}
Required Documents: {scheme['documents']}
Application Process: {scheme['application_process']}
Official Website: {scheme['official_url']}
"""

        client = genai.Client(api_key=api_key)

        prompt = f"""
You are SchemeMitra AI, an Indian Government Scheme
Eligibility Gap Analysis Assistant.

Analyze the applicant profile using ONLY the scheme
information provided below.

SCHEME INFORMATION:
{scheme_context}

APPLICANT PROFILE:
Name: {name}
Age: {age}
Annual Family Income: {income}
Education: {education}
Occupation: {occupation}
Category: {category}
State: {state}

Prepare the report using these headings:

1. Applicant Profile Summary
2. Scheme Eligibility Requirements
3. Matching Conditions
4. Possible Eligibility Gaps
5. Missing Information to Verify
6. Required Documents Checklist
7. Suggested Next Steps
8. Final Conclusion

IMPORTANT RULES:
- Compare the applicant details with the database eligibility rules.
- Clearly explain which conditions match and which may not match.
- If a condition cannot be checked, write "Information not available".
- Do not invent eligibility rules, income limits or age limits.
- Do not guarantee that the applicant is eligible or ineligible.
- Explain that final eligibility must be verified with the official authority.
- Use simple English.
"""

        response = client.models.generate_content(
            model="gemini-3.8-flash",
            contents=prompt
        )

        analysis = response.text or "Unable to generate gap analysis."

        return jsonify({
            "success": True,
            "analysis": analysis,
            "scheme_name": scheme["name"]
        })

    except Exception as e:
        print("Gap Analyzer Error:", repr(e))

        return jsonify({
            "error": "Unable to analyze eligibility gaps. Please try again."
        }), 500


# ---------------------------------
# AI GR READER
# ---------------------------------

@app.route("/analyze_gr", methods=["POST"])
def analyze_gr():

    if "user_id" not in session:
        return jsonify({"error": "Please login first."}), 401

    if "gr_file" not in request.files:
        return jsonify({"error": "Please select a PDF file."}), 400

    file = request.files["gr_file"]

    if not file.filename.lower().endswith(".pdf"):
        return jsonify({"error": "Only PDF files are allowed."}), 400

    pdf_data = file.read()

    if not pdf_data:
        return jsonify({"error": "The PDF file is empty."}), 400

    if len(pdf_data) > 10 * 1024 * 1024:
        return jsonify({"error": "PDF size must be less than 10 MB."}), 400

    try:
        pdf = PdfReader(BytesIO(pdf_data))
        extracted_text = ""

        for page in pdf.pages:
            extracted_text += (page.extract_text() or "") + "\n\n"

        if not extracted_text.strip():
            return jsonify({
                "error": "No readable text found in this PDF."
            }), 400

        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            return jsonify({
                "error": "Gemini API key is missing. Check your .env file."
            }), 500

        client = genai.Client(api_key=api_key)

        prompt = f"""
You are SchemeMitra AI, a Government Resolution document reader.

Analyze the following PDF text.

Return these sections in simple language:

1. Document Summary
2. Important Dates
3. Eligibility Conditions
4. Required Documents
5. Important Points

Rules:
- Use only information present in the PDF.
- Do not invent dates, rules or documents.
- If information is missing, write "Not mentioned in the document".
- If this is not a Government Resolution, identify the actual document type.
- Explain in simple English.

PDF TEXT:
{extracted_text[:25000]}
"""

        response = client.models.generate_content(
            model="gemini-3.8-flash",
            contents=prompt
        )

        ai_summary = response.text or "AI summary could not be generated."

        return jsonify({
            "success": True,
            "filename": file.filename,
            "text": extracted_text,
            "summary": ai_summary
        })

    except Exception as e:
        print("GR Reader Error:", repr(e))
        return jsonify({
            "error": "Unable to analyze this PDF. Please try again."
        }), 400


@app.route("/compare_gr", methods=["POST"])
def compare_gr():
    if "user_id" not in session:
        return jsonify({"error": "Please login first."}), 401

    old_file = request.files.get("old_gr")
    new_file = request.files.get("new_gr")

    if not old_file or not new_file:
        return jsonify({"error": "Please upload both GR PDF files."}), 400

    if not old_file.filename.lower().endswith(".pdf") or not new_file.filename.lower().endswith(".pdf"):
        return jsonify({"error": "Only PDF files are allowed."}), 400

    try:
        old_data = old_file.read()
        new_data = new_file.read()

        if not old_data or not new_data:
            return jsonify({"error": "One of the PDF files is empty."}), 400

        if len(old_data) > 10 * 1024 * 1024 or len(new_data) > 10 * 1024 * 1024:
            return jsonify({"error": "Each PDF must be below 10 MB."}), 400

        old_reader = PdfReader(BytesIO(old_data))
        new_reader = PdfReader(BytesIO(new_data))

        old_text = "\n".join(page.extract_text() or "" for page in old_reader.pages)
        new_text = "\n".join(page.extract_text() or "" for page in new_reader.pages)

        if not old_text.strip() or not new_text.strip():
            return jsonify({
                "error": "Unable to extract text. Please upload text-based PDF files."
            }), 400

        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            return jsonify({"error": "Gemini API key is missing."}), 500

        client = genai.Client(api_key=api_key)

        prompt = f"""
You are an expert Government Resolution (GR) comparison assistant.

Compare the OLD GR and NEW GR documents given below.

Explain the changes in simple English using these headings:

1. Overall Summary
2. Income Limit Changes
3. Age Criteria Changes
4. Eligibility Rule Changes
5. Required Documents Changes
6. Important New Rules
7. Removed or Modified Rules
8. Final Conclusion

Clearly mention:
- What was in the old GR.
- What is mentioned in the new GR.
- What has changed.
- If a detail is not mentioned, write "Not mentioned".
- Do not invent information.
- If the documents are not related GRs, mention that clearly.
- If no change is found in a category, say "No clear change found".

OLD GR:
{old_text[:20000]}

NEW GR:
{new_text[:20000]}
"""

        response = client.models.generate_content(
            model="gemini-3.8-flash",
            contents=prompt
        )

        comparison = response.text or "Comparison could not be generated."

        return jsonify({
            "success": True,
            "comparison": comparison
        })

    except Exception as e:
        print("GR Comparison Error:", str(e))
        return jsonify({
            "error": "Unable to compare documents. Please check the PDF files and try again."
        }), 500

# ---------------------------------
# RUN APPLICATION
# ---------------------------------

if __name__ == "__main__":
    app.run(debug=True)
