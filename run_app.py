import subprocess
import sys
import time
import os
import signal

def run():
    root_dir = os.path.dirname(os.path.abspath(__file__))
    backend_dir = os.path.join(root_dir, "backend")
    frontend_dir = os.path.join(root_dir, "frontend")

    python_exe = os.path.join(backend_dir, ".venv", "Scripts", "python.exe")
    if not os.path.exists(python_exe):
        python_exe = sys.executable

    print("==================================================")
    print("  ExpenseFlow: Flask + React Expense Tracker      ")
    print("==================================================")
    print("Starting Flask Backend on http://127.0.0.1:5000 ...")
    backend_proc = subprocess.Popen([python_exe, "app.py"], cwd=backend_dir)

    # Allow backend to start
    time.sleep(1.5)

    print("Starting React Frontend on http://localhost:5173 ...")
    npm_cmd = "npm.cmd" if sys.platform == "win32" else "npm"
    frontend_proc = subprocess.Popen([npm_cmd, "run", "dev"], cwd=frontend_dir)

    print("\n[SUCCESS] Application is running!")
    print("Backend API:  http://127.0.0.1:5000")
    print("Frontend UI:  http://localhost:5173")
    print("Press Ctrl+C to terminate both servers.\n")

    def signal_handler(sig, frame):
        print("\nStopping servers...")
        backend_proc.terminate()
        frontend_proc.terminate()
        sys.exit(0)

    signal.signal(signal.SIGINT, signal_handler)

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        backend_proc.terminate()
        frontend_proc.terminate()

if __name__ == "__main__":
    run()
