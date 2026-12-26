
import json
import subprocess
import sys
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]

GENERATOR = PROJECT_ROOT / "src" / "matcher" / "data_gen.py"

DATA_DIR = PROJECT_ROOT / "data" / "synthetic"


def test_dataset_generation():

    # Check that generator file exists
    assert GENERATOR.exists(), f"Generator not found: {GENERATOR}"

    # Run generator for the first time
    subprocess.run(
        [sys.executable, str(GENERATOR)],
        cwd=PROJECT_ROOT,
        check=True
    )

    filenames = [
        "candidates.json",
        "jobs.json",
        "applications.json"
    ]

    first_run = {
        name: (DATA_DIR / name).read_bytes()
        for name in filenames
    }

    # Run generator for the second time
    subprocess.run(
        [sys.executable, str(GENERATOR)],
        cwd=PROJECT_ROOT,
        check=True
    )

    second_run = {
        name: (DATA_DIR / name).read_bytes()
        for name in filenames
    }

    # Check reproducibility
    assert first_run == second_run

    # Load generated datasets
    candidates = json.loads(first_run["candidates.json"])
    jobs = json.loads(first_run["jobs.json"])
    applications = json.loads(first_run["applications.json"])

    # Check dataset sizes
    assert len(candidates) == 300
    assert len(jobs) == 60
    assert len(applications) == 1200

    # Check candidate structure
    assert set(candidates[0]) == {
        "candidate_id",
        "city",
        "years_exp",
        "raw_skills",
        "resume_text"
    }

    # Check job structure
    assert set(jobs[0]) == {
        "job_id",
        "title",
        "required_skills",
        "preferred_skills",
        "created_at"
    }

    # Check application structure
    assert set(applications[0]) == {
        "candidate_id",
        "job_id",
        "applied_at",
        "shortlisted"
    }

    # Check shortlisted values
    assert all(
        app["shortlisted"] in [0, 1]
        for app in applications
    )
