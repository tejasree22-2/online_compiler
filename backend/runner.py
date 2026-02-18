import subprocess
import tempfile
import os

def run_python(code):
    with tempfile.TemporaryDirectory() as temp_dir:
        file_path = os.path.join(temp_dir, "main.py")

        with open(file_path, "w") as f:
            f.write(code)

        try:
            result = subprocess.run(
                ["python3", file_path],
                capture_output=True,
                text=True,
                timeout=3
            )
            return result.stdout, result.stderr
        except subprocess.TimeoutExpired:
            return "", "❌ Time Limit Exceeded (3 seconds)"


def run_c(code):
    with tempfile.TemporaryDirectory() as temp_dir:
        c_file = os.path.join(temp_dir, "main.c")
        exe_file = os.path.join(temp_dir, "main")

        with open(c_file, "w") as f:
            f.write(code)

        try:
            compile_result = subprocess.run(
                ["gcc", c_file, "-o", exe_file],
                capture_output=True,
                text=True,
                timeout=3
            )

            if compile_result.returncode != 0:
                return "", compile_result.stderr

            run_result = subprocess.run(
                [exe_file],
                capture_output=True,
                text=True,
                timeout=3
            )
            return run_result.stdout, run_result.stderr

        except subprocess.TimeoutExpired:
            return "", "❌ Time Limit Exceeded (3 seconds)"


def run_java(code):
    with tempfile.TemporaryDirectory() as temp_dir:
        java_file = os.path.join(temp_dir, "Main.java")

        with open(java_file, "w") as f:
            f.write(code)

        try:
            compile_result = subprocess.run(
                ["javac", java_file],
                capture_output=True,
                text=True,
                timeout=3
            )

            if compile_result.returncode != 0:
                return "", compile_result.stderr

            run_result = subprocess.run(
                ["java", "-cp", temp_dir, "Main"],
                capture_output=True,
                text=True,
                timeout=3
            )
            return run_result.stdout, run_result.stderr

        except subprocess.TimeoutExpired:
            return "", "❌ Time Limit Exceeded (3 seconds)"
