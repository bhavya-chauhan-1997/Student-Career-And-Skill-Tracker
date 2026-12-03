import csv
import os
from datetime import datetime

STUDENTS_FILE = "students.csv"
SKILLS_FILE = "skills.csv"
ACTIVITIES_FILE = "activities.csv"

VALID_LEVELS = ("Beginner", "Intermediate", "Advanced")
LEVEL_WEIGHTS = {"Beginner": 1, "Intermediate": 2, "Advanced": 3}

ROLE_BENCHMARKS = {
    "SDE": {
        "required_skills": {"python", "dsa", "git", "sql", "oops"},
        "min_certs": 2,
        "min_internships": 1,
    },
    "Data Analyst": {
        "required_skills": {"python", "sql", "excel", "statistics", "pandas"},
        "min_certs": 2,
        "min_internships": 1,
    },
    "Web Developer": {
        "required_skills": {"html", "css", "javascript", "python", "sql"},
        "min_certs": 2,
        "min_internships": 1,
    },
}


# 1. Initialize CSV Files
def initialize_files():
    files_headers = {
        STUDENTS_FILE: ["enrollment_id", "name", "branch", "target_role"],
        SKILLS_FILE: ["enrollment_id", "skill_name", "level", "date_added"],
        ACTIVITIES_FILE: [
            "enrollment_id",
            "type",
            "title",
            "organization",
            "status",
        ],
    }
    for filename, headers in files_headers.items():
        if not os.path.exists(filename):
            with open(filename, mode="w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerow(headers)


def read_csv(filename):
    records = []
    try:
        with open(filename, mode="r", newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                records.append(row)
    except FileNotFoundError:
        initialize_files()
    return records


def append_csv(filename, row_dict, fieldnames):
    with open(filename, mode="a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writerow(row_dict)


# 2. Register Student Profile
def register_student():
    print("\n--- REGISTER STUDENT PROFILE ---")
    enroll_id = (
        input("Enter Enrollment ID (e.g., S26CSEU2308): ").strip().upper()
    )
    if not enroll_id:
        print("Error: Enrollment ID cannot be empty.")
        return

    students = read_csv(STUDENTS_FILE)
    if any(s["enrollment_id"] == enroll_id for s in students):
        print("Error: Student with this Enrollment ID already exists.")
        return

    name = input("Enter Student Name: ").strip()
    branch = input("Enter Branch (e.g., B.Tech CSE): ").strip()
    print("Available Target Roles:", ", ".join(ROLE_BENCHMARKS.keys()))
    target_role = input("Enter Target Role: ").strip()

    if target_role not in ROLE_BENCHMARKS:
        print("Invalid role selected. Defaulting to 'SDE'.")
        target_role = "SDE"

    append_csv(
        STUDENTS_FILE,
        {
            "enrollment_id": enroll_id,
            "name": name,
            "branch": branch,
            "target_role": target_role,
        },
        ["enrollment_id", "name", "branch", "target_role"],
    )
    print(f"Success: Profile registered for {name} ({enroll_id}).")


# 3. Add Skill
def add_skill():
    print("\n--- ADD / LOG TECHNICAL SKILL ---")
    enroll_id = input("Enter Enrollment ID: ").strip().upper()
    students = read_csv(STUDENTS_FILE)
    if not any(s["enrollment_id"] == enroll_id for s in students):
        print("Error: Enrollment ID not found. Register student first.")
        return

    skill_name = input("Enter Skill Name (e.g., Python, DSA, SQL): ").strip()
    print("Select Proficiency Level: 1. Beginner  2. Intermediate  3. Advanced")
    lvl_choice = input("Enter choice (1-3): ").strip()
    level_map = {"1": "Beginner", "2": "Intermediate", "3": "Advanced"}

    if lvl_choice not in level_map:
        print("Invalid choice. Defaulting to Beginner.")
        level = "Beginner"
    else:
        level = level_map[lvl_choice]

    date_str = datetime.now().strftime("%Y-%m-%d")
    append_csv(
        SKILLS_FILE,
        {
            "enrollment_id": enroll_id,
            "skill_name": skill_name,
            "level": level,
            "date_added": date_str,
        },
        ["enrollment_id", "skill_name", "level", "date_added"],
    )
    print(f"Success: Skill '{skill_name}' ({level}) saved to {SKILLS_FILE}.")


# 4. Log Certification or Internship
def add_activity():
    print("\n--- LOG CERTIFICATION / INTERNSHIP ---")
    enroll_id = input("Enter Enrollment ID: ").strip().upper()
    students = read_csv(STUDENTS_FILE)
    if not any(s["enrollment_id"] == enroll_id for s in students):
        print("Error: Enrollment ID not found.")
        return

    print("Activity Type: 1. Certification  2. Internship")
    type_choice = input("Enter choice (1-2): ").strip()
    act_type = "Certification" if type_choice == "1" else "Internship"

    title = input(f"Enter {act_type} Title / Role: ").strip()
    org = input("Enter Platform / Company Name: ").strip()
    status = input(
        "Enter Status (Completed / Ongoing / Applied / Selected): "
    ).strip()

    append_csv(
        ACTIVITIES_FILE,
        {
            "enrollment_id": enroll_id,
            "type": act_type,
            "title": title,
            "organization": org,
            "status": status,
        },
        ["enrollment_id", "type", "title", "organization", "status"],
    )
    print(f"Success: {act_type} '{title}' recorded.")


# 5. View Student Profile & Search
def view_student_profile():
    print("\n--- VIEW STUDENT CAREER RECORD ---")
    enroll_id = input("Enter Enrollment ID: ").strip().upper()
    students = read_csv(STUDENTS_FILE)
    student = next(
        (s for s in students if s["enrollment_id"] == enroll_id), None
    )

    if not student:
        print("Record not found.")
        return

    skills = [
        s for s in read_csv(SKILLS_FILE) if s["enrollment_id"] == enroll_id
    ]
    activities = [
        a for a in read_csv(ACTIVITIES_FILE) if a["enrollment_id"] == enroll_id
    ]

    print("\n" + "=" * 50)
    print(f"Name        : {student['name']} ({enroll_id})")
    print(f"Branch      : {student['branch']}")
    print(f"Target Role : {student['target_role']}")
    print("-" * 50)
    print("Skills:")
    if skills:
        for idx, sk in enumerate(skills, 1):
            print(
                f"  {idx}. {sk['skill_name']} [{sk['level']}] (Added: {sk['date_added']})"
            )
    else:
        print("  No skills recorded.")

    print("\nCertifications & Internships:")
    if activities:
        for idx, act in enumerate(activities, 1):
            print(
                f"  {idx}. [{act['type']}] {act['title']} @ {act['organization']} - {act['status']}"
            )
    else:
        print("  No activities recorded.")
    print("=" * 50)


# 6. Computational Feature: Rule-Based Career Readiness & Role Matching
def evaluate_career_readiness():
    print("\n--- RULE-BASED CAREER READINESS & ROLE MATCHING ---")
    enroll_id = input("Enter Enrollment ID: ").strip().upper()
    students = read_csv(STUDENTS_FILE)
    student = next(
        (s for s in students if s["enrollment_id"] == enroll_id), None
    )

    if not student:
        print("Error: Student not found.")
        return

    role = student["target_role"]
    benchmark = ROLE_BENCHMARKS[role]
    req_skills = benchmark["required_skills"]

    student_skills = [
        s for s in read_csv(SKILLS_FILE) if s["enrollment_id"] == enroll_id
    ]
    activities = [
        a for a in read_csv(ACTIVITIES_FILE) if a["enrollment_id"] == enroll_id
    ]

    acquired_set = {s["skill_name"].strip().lower() for s in student_skills}
    matched_skills = req_skills.intersection(acquired_set)
    missing_skills = req_skills.difference(acquired_set)

    # Scoring Breakdown (Max 100 Points):
    # 1. Core Skill Match: up to 50 points
    skill_score = (
        (len(matched_skills) / len(req_skills)) * 50 if req_skills else 0
    )

    # 2. Proficiency Depth Bonus: up to 20 points
    total_weight = sum(
        LEVEL_WEIGHTS.get(s["level"], 1)
        for s in student_skills
        if s["skill_name"].strip().lower() in req_skills
    )
    max_weight = len(req_skills) * 3
    depth_score = min(20, (total_weight / max_weight) * 20) if max_weight else 0

    # 3. Certifications: up to 15 points
    completed_certs = sum(
        1
        for a in activities
        if a["type"] == "Certification"
        and a["status"].lower() == "completed"
    )
    cert_score = min(15, (completed_certs / benchmark["min_certs"]) * 15)

    # 4. Internships: up to 15 points
    internships = sum(1 for a in activities if a["type"] == "Internship")
    intern_score = min(15, (internships / benchmark["min_internships"]) * 15)

    total_score = round(skill_score + depth_score + cert_score + intern_score, 1)

    if total_score >= 80:
        level = "Industry Ready (Very High)"
    elif total_score >= 60:
        level = "Strong Candidate (High)"
    elif total_score >= 40:
        level = "Developing (Moderate)"
    else:
        level = "Beginner Stage (Needs Skill Building)"

    print("\n" + "=" * 50)
    print(f"READINESS REPORT FOR {student['name']} -> TARGET: {role}")
    print("=" * 50)
    print(f"Overall Readiness Score : {total_score}%")
    print(f"Readiness Category      : {level}")
    print(
        f"Matched Core Skills     : {', '.join(matched_skills) if matched_skills else 'None'}"
    )
    print(
        f"Missing Skill Gaps      : {', '.join(missing_skills) if missing_skills else 'None (All covered!)'}"
    )
    print("=" * 50)


# 7. Statistical Summary Report
def generate_statistics():
    print("\n--- SYSTEM STATISTICAL SUMMARY ---")
    students = read_csv(STUDENTS_FILE)
    skills = read_csv(SKILLS_FILE)
    activities = read_csv(ACTIVITIES_FILE)

    print(f"Total Registered Students : {len(students)}")
    print(f"Total Skill Entries       : {len(skills)}")
    print(f"Total Activities Logged   : {len(activities)}")

    skill_counts = {}
    for s in skills:
        name = s["skill_name"].strip().title()
        skill_counts[name] = skill_counts.get(name, 0) + 1

    print("\nTop Recorded Skills:")
    if skill_counts:
        for k, v in sorted(
            skill_counts.items(), key=lambda x: x[1], reverse=True
        ):
            print(f"  - {k}: {v} student(s)")
    else:
        print("  No skill data available.")


# Main Control Loop
def main():
    initialize_files()
    while True:
        print("\n=== STUDENT CAREER & SKILL TRACKER ===")
        print("1. Register Student Profile")
        print("2. Add / Log Technical Skill")
        print("3. Log Certification / Internship")
        print("4. View Student Career Record")
        print("5. Evaluate Career Readiness Score (Smart Feature)")
        print("6. Generate System Statistics")
        print("7. Exit")

        choice = input("Enter your choice (1-7): ").strip()

        if choice == "1":
            register_student()
        elif choice == "2":
            add_skill()
        elif choice == "3":
            add_activity()
        elif choice == "4":
            view_student_profile()
        elif choice == "5":
            evaluate_career_readiness()
        elif choice == "6":
            generate_statistics()
        elif choice == "7":
            print("Exiting Student Career & Skill Tracker. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 7.")


if __name__ == "__main__":
    main()