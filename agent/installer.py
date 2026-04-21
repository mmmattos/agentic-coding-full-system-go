import subprocess
import sys
import os
import re


def install_missing(error: str | None, workdir: str) -> bool:
    """
    Attempts to fix environment/dependency issues based on error output.

    Returns:
        True  -> something was installed/fixed
        False -> nothing actionable
    """

    if not error:
        return False

    error_lower = error.lower()

    backend_path = os.path.join(workdir, "backend")
    frontend_path = os.path.join(workdir, "frontend")

    # --------------------------------------------------------
    # GO MODULE ISSUES
    # --------------------------------------------------------
    if "go.mod file not found" in error_lower:
        print("[installer] Initializing go module")

        subprocess.run(
            ["go", "mod", "init", "backend"],
            cwd=backend_path
        )

        subprocess.run(
            ["go", "mod", "tidy"],
            cwd=backend_path
        )

        return True

    if "cannot find module" in error_lower or "no required module provides package" in error_lower:
        print("[installer] Running go mod tidy")

        subprocess.run(
            ["go", "mod", "tidy"],
            cwd=backend_path
        )

        return True

    # --------------------------------------------------------
    # NPM / FRONTEND
    # --------------------------------------------------------
    if "npm" in error_lower or "node_modules" in error_lower:
        if os.path.exists(frontend_path):
            print("[installer] Installing npm dependencies")

            subprocess.run(
                ["npm", "install"],
                cwd=frontend_path
            )
            return True

    # --------------------------------------------------------
    # PYTHON MODULE (requests etc.)
    # --------------------------------------------------------
    if "no module named" in error_lower:
        try:
            pkg = re.findall(r"No module named ['\"](.+?)['\"]", error)[0]
        except:
            return False

        # Avoid installing internal modules
        if pkg.startswith(("agent", "backend", "frontend")):
            print(f"[installer] Skipping internal module: {pkg}")
            return False

        print(f"[installer] Installing python package: {pkg}")

        subprocess.run(
            [sys.executable, "-m", "pip", "install", pkg]
        )

        return True

    return False