"""Developer onboarding check script.

Validates a new developer's Python environment by running a series
of checks and generating a pass/fail report saved to setup_report.txt.

Usage:
    python onboard.py
    python onboard.py --verbose
    python onboard.py --fix
"""

import argparse
import importlib.metadata
import os
import shutil
import sys
import time

import requests


def check_python_version():
    """Check if Python version is 3.10 or above."""
    v = sys.version_info
    version_str = f"{v.major}.{v.minor}.{v.micro}"
    if v.major >= 3 and v.minor >= 10:
        return ("PASS", f"Python version: {version_str} (>= 3.10 required)", "")
    return (
        "FAIL",
        f"Python version: {version_str} (< 3.10, upgrade needed)",
        "Download Python 3.11 from https://www.python.org/downloads/",
    )


def check_virtual_env():
    """Check if script is running inside a virtual environment."""
    if sys.prefix != sys.base_prefix:
        env_name = os.path.basename(sys.prefix)
        return ("PASS", f"Virtual environment: Active ({env_name})", "")
    return (
        "FAIL",
        "Virtual environment: Not active",
        "Run: python -m venv onboarding_env && source onboarding_env/bin/activate",
    )


def check_packages(verbose=False):
    """List all installed packages and check required ones."""
    required = ["numpy", "requests", "pylint", "black"]
    results = []
    for pkg in required:
        try:
            version = importlib.metadata.version(pkg)
            detail = f"version {version}" if verbose else ""
            results.append(("PASS", f"{pkg} installed{': ' + detail if detail else ''}", ""))
        except importlib.metadata.PackageNotFoundError:
            results.append(
                ("FAIL", f"{pkg} NOT installed", f"Run: pip install {pkg}")
            )
    return results


def check_tools():
    """Check if pylint and black are importable."""
    results = []
    for tool in ["pylint", "black"]:
        try:
            version = importlib.metadata.version(tool)
            results.append(("PASS", f"{tool} installed: version {version}", ""))
        except importlib.metadata.PackageNotFoundError:
            results.append(
                ("FAIL", f"{tool} NOT installed", f"Run: pip install {tool}")
            )
    return results


def check_internet():
    """Test internet connectivity by hitting a public URL."""
    try:
        requests.get("https://www.google.com", timeout=5)
        return ("PASS", "Internet connectivity: OK", "")
    except requests.ConnectionError:
        return (
            "FAIL",
            "Internet connectivity: FAILED",
            "Check your network connection",
        )


def check_disk_space():
    """Check available disk space and warn if below 1GB."""
    usage = shutil.disk_usage("/")
    free_gb = usage.free / (1024**3)
    if free_gb >= 1.0:
        return ("PASS", f"Disk space: {free_gb:.2f} GB free", "")
    return (
        "FAIL",
        f"Disk space: {free_gb:.2f} GB free (< 1GB threshold)",
        "Free up disk space before proceeding",
    )


def fix_missing_packages(results):
    """Attempt to install missing packages automatically (--fix mode)."""
    import subprocess  # pylint: disable=import-outside-toplevel

    for status, message, fix in results:
        if status == "FAIL" and fix.startswith("Run: pip install"):
            package = fix.replace("Run: pip install ", "").strip()
            print(f"  → Attempting to install {package}...")
            subprocess.run(
                [sys.executable, "-m", "pip", "install", package],
                check=False,
                capture_output=True,
            )


def generate_report(results, total_time):
    """Generate summary report and save to setup_report.txt."""
    lines = ["=== Developer Onboarding Check ===\n"]
    passed = 0
    for status, message, _ in results:
        lines.append(f"[{status}] {message}")
        if status == "PASS":
            passed += 1
    total = len(results)
    symbol = "✓" if passed == total else "✗"
    lines.append(f"\n---")
    lines.append(f"Result: {passed}/{total} checks passed {symbol}")
    lines.append(f"Total execution time: {total_time:.3f}s")

    report = "\n".join(lines)
    print(report)

    with open("setup_report.txt", "w", encoding="utf-8") as file:
        file.write(report)
    print("\nReport saved to: setup_report.txt")


def run_checks(verbose=False):
    """Run all onboarding checks with individual timing."""
    results = []
    check_fns = [
        ("Python Version", check_python_version),
        ("Virtual Env", check_virtual_env),
        ("Internet", check_internet),
        ("Disk Space", check_disk_space),
    ]

    for name, fn in check_fns:
        start = time.time()
        result = fn()
        elapsed = time.time() - start
        if verbose:
            print(f"  {name}: {elapsed:.3f}s")
        results.append(result)

    # Package checks
    start = time.time()
    pkg_results = check_packages(verbose=verbose)
    elapsed = time.time() - start
    if verbose:
        print(f"  Package checks: {elapsed:.3f}s")
    results.extend(pkg_results)

    return results


def parse_args():
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(
        description="Developer onboarding environment checker."
    )
    parser.add_argument(
        "--verbose",
        action="store_true",
        help="Show extra detail for each check including timing",
    )
    parser.add_argument(
        "--fix",
        action="store_true",
        help="Attempt to automatically install missing packages",
    )
    return parser.parse_args()


def main():
    """Run all onboarding checks and generate the report."""
    args = parse_args()

    print("Running onboarding checks...\n")
    overall_start = time.time()

    results = run_checks(verbose=args.verbose)

    if args.fix:
        print("\n[--fix mode] Attempting to resolve failures...")
        fix_missing_packages(results)
        print("Re-running checks after fixes...\n")
        results = run_checks(verbose=args.verbose)

    total_time = time.time() - overall_start
    print()
    generate_report(results, total_time)


if __name__ == "__main__":
    main()
