import subprocess
import os

def run_all():
    test_dir = "./tests"
    for file in os.listdir(test_dir):
        if file.startswith("test_"):
            subprocess.run(["python", f"{test_dir}/{file}"])

if __name__ == "__main__":
    run_all()
