import subprocess
import sys

def main():
    result = subprocess.run([sys.executable, "editdistance_test.py"])
    if result.returncode == 0:
        print("Grade: PASS (100%)")
    else:
        print("Grade: FAIL")

if __name__ == "__main__":
    main()