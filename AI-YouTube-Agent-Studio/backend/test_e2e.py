import subprocess
import time
import sys
import os

def run_test():
    print("Starting backend server in demo mode...")
    env = os.environ.copy()
    env["RUN_MODE"] = "demo"
    
    # Start uvicorn server in a subprocess
    server_process = subprocess.Popen(
        [r".\venv\Scripts\python", "-m", "uvicorn", "app.main:app", "--host", "127.0.0.1", "--port", "8000"],
        cwd=r"c:\Users\hsseh\AI-YOUTUBE-AGENT\AI-YouTube-Agent-Studio\backend",
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        env=env,
        text=True
    )
    
    # Wait a few seconds for uvicorn to start up
    time.sleep(3)
    
    # We can check if uvicorn is running
    if server_process.poll() is not None:
        print("Failed to start server. Output:")
        stdout, stderr = server_process.communicate()
        print("STDOUT:", stdout)
        print("STDERR:", stderr)
        sys.exit(1)
        
    print("Backend server started successfully.")
    
    try:
        import httpx
        
        # 1. Start mission
        print("Sending POST request to start mission...")
        response = httpx.post("http://127.0.0.1:8000/api/start-mission", json={"topic": "The Future of AI Video"})
        response.raise_for_status()
        res_data = response.json()
        mission_id = res_data.get("mission_id")
        print(f"Mission started successfully! ID: {mission_id}")
        
        assert mission_id is not None, "Failed to get mission_id"
        
        # 2. Listen to the stream
        print("Listening to SSE mission stream...")
        with httpx.stream("GET", f"http://127.0.0.1:8000/api/mission-stream/{mission_id}", timeout=60.0) as r:
            last_progress = -1
            logs_seen = set()
            for line in r.iter_lines():
                if line.startswith("data: "):
                    import json
                    data = json.loads(line[6:])
                    
                    progress = data.get("progress", 0)
                    status = data.get("status", "")
                    agents = data.get("agents", {})
                    output = data.get("output", {})
                    logs = data.get("logs", [])
                    
                    # Print new logs
                    for log in logs:
                        log_key = (log.get("timestamp"), log.get("message"))
                        if log_key not in logs_seen:
                            logs_seen.add(log_key)
                            print(f"  LOG: [{log.get('timestamp')}] {log.get('message')} ({log.get('type')})")
                            
                    if progress != last_progress:
                        print(f"Progress: {progress}% (Status: {status})")
                        print(f"Agents status: {agents}")
                        last_progress = progress
                        
                    if status == "complete":
                        print("Mission completed successfully!")
                        # Verify outputs
                        print("Verifying output tab payloads...")
                        print(f"  Ideas: {bool(output.get('Ideas'))}")
                        print(f"  Script: {bool(output.get('Script'))}")
                        print(f"  Scenes: {bool(output.get('Scenes'))}")
                        print(f"  Assets: {bool(output.get('Assets'))}")
                        print(f"  SEO: {bool(output.get('SEO'))}")
                        
                        assert output.get("Ideas"), "Ideas empty"
                        assert output.get("Script"), "Script empty"
                        assert output.get("Scenes"), "Scenes empty"
                        assert output.get("Assets"), "Assets empty"
                        assert output.get("SEO"), "SEO empty"
                        print("All outputs verified successfully!")
                        break
                        
                    if status == "error":
                        error_details = data.get("error_details", "No details")
                        print(f"Mission failed with error: {error_details}")
                        sys.exit(1)
                        
    except Exception as e:
        print("Error during integration test:", e)
        import traceback
        traceback.print_exc()
        sys.exit(1)
    finally:
        print("Stopping backend server...")
        server_process.terminate()
        server_process.wait()
        print("Backend server stopped.")

if __name__ == "__main__":
    run_test()
