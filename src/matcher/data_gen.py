import random
import json
from pathlib import Path
from datetime import datetime, timedelta


SEED = 42
random.seed(SEED)


def generate_candidates(count=300):
    cities = ["Lahore", "Karachi", "Islamabad", "Multan", "Peshawar"]

    skill_pool = [
        "Python", "python ", "Java", "JavaScript",
        "Node.js", "NodeJS", "SQL", "Excel",
        "Machine Learning", "HTML", "CSS", "React"
    ]

    candidates = []

    for i in range(1, count + 1):
        skills = random.sample(skill_pool, random.randint(0, 5))

        candidate = {
            "candidate_id": f"C{i:03d}",
            "city": random.choice(cities),
            "years_exp": random.choice([0, 0, 0, 1, 2, 3, 4, 5, 6]),
            "raw_skills": skills,
            "resume_text": (
                f"Candidate with experience in {' '.join(skills)}"
            )
        }

        candidates.append(candidate)

    return candidates
def generate_jobs(count=60):
    titles = [
        "Python Developer",
        "Data Analyst",
        "Machine Learning Engineer",
        "Frontend Developer",
        "Backend Developer",
        "AI Engineer",
        "Software Tester"
    ]

    skill_pool = [
        "Python", "Java", "SQL", "JavaScript",
        "Node.js", "React", "Machine Learning",
        "Excel", "HTML", "CSS"
    ]

    jobs = []

    start_date = datetime(2026, 1, 1)

    for i in range(1, count + 1):
        required = random.sample(skill_pool, random.randint(2, 4))
        preferred = random.sample(skill_pool, random.randint(1, 3))

        job = {
            "job_id": f"J{i:03d}",
            "title": random.choice(titles),
            "required_skills": required,
            "preferred_skills": preferred,
            "created_at": (
                start_date + timedelta(days=random.randint(0, 180))
            ).isoformat()
        }

        jobs.append(job)

    return jobs
def generate_applications(candidates, jobs, count=1200):
    applications = []

    start_date = datetime(2026, 1, 1)

    for i in range(count):
        candidate = random.choice(candidates)
        job = random.choice(jobs)

        application = {
            "candidate_id": candidate["candidate_id"],
            "job_id": job["job_id"],
            "applied_at": (
                start_date + timedelta(days=random.randint(0, 180))
            ).isoformat(),
            "shortlisted": random.choice([0, 1])
        }

        applications.append(application)

    return applications
def main():
    candidates = generate_candidates(300)
    jobs = generate_jobs(60)
    applications = generate_applications(
        candidates, jobs, 1200
    )

    project_root = Path(__file__).resolve().parents[2]
    output_dir = project_root / "data" / "synthetic"
    output_dir.mkdir(parents=True, exist_ok=True)

    datasets = {
        "candidates.json": candidates,
        "jobs.json": jobs,
        "applications.json": applications
    }

    for filename, data in datasets.items():
        with open(output_dir / filename, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=2, ensure_ascii=False)

    print("Dataset generated successfully!")
    print(f"Candidates: {len(candidates)}")
    print(f"Jobs: {len(jobs)}")
    print(f"Applications: {len(applications)}")


if __name__ == "__main__":
    main()