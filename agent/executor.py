import subprocess
import os
import time
import requests


def run_backend(workdir):
    backend_path = os.path.join(workdir, "backend")

    # Ensure Go modules are ready
    subprocess.run(["go", "mod", "tidy"], cwd=backend_path)

    process = subprocess.Popen(
        ["go", "run", "./cmd/server"],
        cwd=backend_path,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True
    )

    # --------------------------------------------------
    # WAIT FOR SERVER TO BE READY
    # --------------------------------------------------
    for _ in range(10):
        try:
            r = requests.get("http://localhost:8000/notes")
            if r.status_code == 200:
                return True, process, ""
        except Exception:
            pass

        time.sleep(0.5)

    # --------------------------------------------------
    # IF NOT READY → REAL ERROR
    # --------------------------------------------------
    out, err = process.communicate()

    print("\n❌ BACKEND ERROR:")
    print(err or out)

    return False, None, err or out


def stop_backend(process):
    if process:
        process.terminate()
        try:
            process.wait(timeout=2)
        except Exception:
            process.kill()