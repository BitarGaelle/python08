import os
import sys
import site

if sys.prefix == sys.base_prefix:
    print("MATRIX STATUS: You're still plugged in\n")

    print(f"Current Python: {sys.executable}")
    print("Virtual Environment: None detected\n")

    print("WARNING: You're in the global environment!")
    print("The machines can see everything you install.\n")

    print("To enter the construct, run:\npython -m venv matrix_env\n\
source matrix_env/bin/activate # On Unix\n\
matrix_env\\Scripts\\activate # On Windows\n")
    print("Then run this program again.")
else:
    print("MATRIX STATUS: Welcome to the construct\n")

    print(f"Current Python: {sys.executable}")
    print(f"Virtual Environment: {os.path.basename(sys.prefix)}")
    print(f"Environment Path: {sys.prefix}")

    print("SUCCESS: You're in an isolated environment!")
    print("Safe to install packages without affecting\nthe global system\n")

    print("Package installation path:")
    print(f"{site.getsitepackages()[0]}")
