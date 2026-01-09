"""Small runner to execute behave tests if installed.

Usage: python runner/run_tests.py
"""
import subprocess
import sys


def run_behave():
    try:
        subprocess.check_call([sys.executable, "-m", "behave"])
    except FileNotFoundError:
        print("behave is not installed in this environment. Install via pip.")
    except subprocess.CalledProcessError as e:
        print(f"behave returned non-zero exit: {e.returncode}")


if __name__ == "__main__":
    run_behave()
