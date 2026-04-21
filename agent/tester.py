import subprocess
import os


def run_tests(workdir):
    backend_path = os.path.join(workdir, "backend")

    result = subprocess.run(
        ["go", "test", "./..."],
        cwd=backend_path,
        capture_output=True,
        text=True
    )

    if result.returncode == 0:
        return True, ""

    return False, result.stdout + result.stderr