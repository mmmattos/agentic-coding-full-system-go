import json
import os

from .config import WORKDIR, MAX_ATTEMPTS, MAX_STAGNATION
from .generator import generate_repo
from .executor import run_backend, stop_backend
from .tester import run_tests
from .validator import validate_api
from .installer import install_missing
from .utils import write_files


def main():
    error = None
    previous_error = None
    stagnation = 0

    os.makedirs(WORKDIR, exist_ok=True)

    for attempt in range(MAX_ATTEMPTS):
        print(f"\n--- Attempt {attempt+1} ---")

        # --------------------------------------------------
        # GENERATE
        # --------------------------------------------------
        raw = generate_repo(error)

        try:
            file_map = json.loads(raw)
        except Exception:
            error = "Invalid JSON from generator"
            continue

        # --------------------------------------------------
        # WRITE FILES
        # --------------------------------------------------
        write_files(WORKDIR, file_map)

        # --------------------------------------------------
        # RUN BACKEND
        # --------------------------------------------------
        ok, process, run_error = run_backend(WORKDIR)

        if not ok:
            print("[executor] Failed to run backend")

            if install_missing(run_error, WORKDIR):
                error = run_error
                continue

            error = run_error
            continue

        # --------------------------------------------------
        # RUN TESTS
        # --------------------------------------------------
        test_ok, test_err = run_tests(WORKDIR)

        if not test_ok:
            print("[tester] Tests failed")

            if install_missing(test_err, WORKDIR):
                error = test_err
                stop_backend(process)
                continue

        # --------------------------------------------------
        # VALIDATE API
        # --------------------------------------------------
        valid, val_err = validate_api()

        stop_backend(process)

        if not valid:
            print("[validator] API validation failed")

            if install_missing(val_err, WORKDIR):
                error = val_err
                continue

        # --------------------------------------------------
        # SUCCESS
        # --------------------------------------------------
        if test_ok and valid:
            print("✅ SUCCESS: System validated")
            return

        # --------------------------------------------------
        # ERROR HANDLING
        # --------------------------------------------------
        current_error = test_err or val_err or run_error or "Unknown error"

        print(f"[agent] Error: {current_error}")

        if current_error == previous_error:
            stagnation += 1
        else:
            stagnation = 0

        if stagnation >= MAX_STAGNATION:
            print("🛑 Stopping: no further progress")
            return

        previous_error = current_error
        error = current_error

    print("❌ FAILED: Max attempts reached")


if __name__ == "__main__":
    main()