import os
import subprocess
import sys

def run_streamlit():
    # Get the absolute path of lease_app.py
    app_path = os.path.join(os.path.dirname(__file__), "PP_lease_app.py")

    # Run streamlit command
    subprocess.run([sys.executable, "-m", "streamlit", "run", app_path])

if __name__ == "__main__":
    run_streamlit()
