from flask import Flask, render_template, request
import os
from werkzeug.utils import secure_filename

from modules.resume_parser import extract_text_from_pdf
from modules.skill_extractor import extract_skills
from modules.comparator import analyze_skill_gap, calculate_similarity

app = Flask(__name__)

# Upload folder config
UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# Create folder if not exists
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        file = request.files["resume"]
        job_desc = request.form["job_desc"]

        if file and job_desc:
            # Secure filename
            filename = secure_filename(file.filename)

            # Full path
            filepath = os.path.join(app.config["UPLOAD_FOLDER"], filename)

            # Save file
            file.save(filepath)

            # Extract text
            resume_text = extract_text_from_pdf(filepath)

            # Extract skills
            resume_skills = extract_skills(resume_text)
            job_skills = extract_skills(job_desc)

            # Skill gap
            matched, missing = analyze_skill_gap(resume_skills, job_skills)

            # Similarity score
            score = calculate_similarity(resume_text, job_desc)

            return render_template(
                "index.html",
                resume_skills=resume_skills,
                job_skills=job_skills,
                matched=matched,
                missing=missing,
                score=score
            )

    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True)