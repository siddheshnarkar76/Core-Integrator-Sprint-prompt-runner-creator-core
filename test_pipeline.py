"""Quick pipeline test script

Usage (from project root with .venv active):
    python test_pipeline.py

It will:
 - POST a prompt to the Integration Bridge
 - Print the returned trace_id and pipeline result
 - Query the Bucket for artifacts by trace_id
 - Print bucket storage-stats
"""
import requests
import sys

BRIDGE = "http://127.0.0.1:8004"
BUCKET = "http://127.0.0.1:8005"


def main(prompt: str = "Design a residential building for Mumbai"):
    print("Posting prompt to Integration Bridge...")
    try:
        resp = requests.post(f"{BRIDGE}/pipeline/execute", json={"prompt": prompt}, timeout=60)
        resp.raise_for_status()
    except Exception as e:
        print("Error calling Integration Bridge:", e)
        sys.exit(1)

    data = resp.json()
    print("Bridge response:")
    print(data)

    trace_id = data.get("trace_id")
    if not trace_id:
        print("No trace_id returned; aborting further checks.")
        return

    print(f"Fetching artifacts for trace_id={trace_id} from Bucket...")
    try:
        r = requests.get(f"{BUCKET}/bucket/artifacts", params={"trace_id": trace_id}, timeout=20)
        r.raise_for_status()
        artifacts = r.json()
    except Exception as e:
        print("Error querying bucket artifacts:", e)
        artifacts = None

    print("Artifacts returned by bucket:")
    print(artifacts)

    print("Fetching bucket storage-stats...")
    try:
        s = requests.get(f"{BUCKET}/bucket/storage-stats", timeout=10)
        s.raise_for_status()
        stats = s.json()
    except Exception as e:
        print("Error fetching storage-stats:", e)
        stats = None

    print("Bucket storage-stats:")
    print(stats)


if __name__ == "__main__":
    prompt = sys.argv[1] if len(sys.argv) > 1 else None
    main(prompt or "Design a residential building for Mumbai")
