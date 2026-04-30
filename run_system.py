import subprocess
import time
import sys
import os

def start_system():
    print("Starting Distributed Arithmetic System...")
    
    base_dir = os.path.dirname(os.path.abspath(__file__))
    backend_dir = os.path.join(base_dir, 'backend')
    
    venv_python = os.path.join(base_dir, 'venv', 'Scripts', 'python.exe')
    python_exe = venv_python if os.path.exists(venv_python) else sys.executable

    processes = []
    
    try:
        # 1. Start Broker
        print("[*] Starting Broker...")
        broker_proc = subprocess.Popen([python_exe, os.path.join(backend_dir, 'queue_broker.py')])
        processes.append(broker_proc)
        time.sleep(1) # Let broker bind

        # 2. Start Workers
        print("[*] Starting 3 Workers...")
        for i in range(3):
            wp = subprocess.Popen([python_exe, os.path.join(backend_dir, 'worker.py'), f'WORKER-0{i+1}'])
            processes.append(wp)
        
        # 3. Start API Client / Web Server
        print("[*] Starting FastAPI Server on port 8000...")
        api_proc = subprocess.Popen([python_exe, '-m', 'uvicorn', 'client_api:app', '--host', '127.0.0.1', '--port', '8000', '--app-dir', backend_dir])
        processes.append(api_proc)
        
        print("\n" + "="*50)
        print("System is running!")
        print("Dashboard available at: http://127.0.0.1:8000")
        print("Press Ctrl+C to stop all components.")
        print("="*50 + "\n")
        
        for p in processes:
            p.wait()

    except KeyboardInterrupt:
        print("\nShutting down system...")
        for p in processes:
            p.terminate()
        for p in processes:
            p.wait()
        print("System shutdown complete.")

if __name__ == '__main__':
    start_system()
