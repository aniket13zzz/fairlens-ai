#!/usr/bin/env python3
"""
FairLens AI v2.0 — Quick Start Entry Point
Run: python run.py
"""
import os
import shutil
import subprocess
import sys


def main():
    print("""
╔══════════════════════════════════════════════╗
║         🔍 FairLens AI v2.0                  ║
║         Know Before You Deploy               ║
╚══════════════════════════════════════════════╝
    """)

    if not os.path.exists(".env") and os.path.exists(".env.example"):
        print("ℹ️  No .env found. Copying .env.example → .env")
        shutil.copy(".env.example", ".env")
        print("   Edit .env to configure API keys and session backend.\n")

    try:
        from dotenv import load_dotenv
        load_dotenv()
    except ImportError:
        pass

    host = os.getenv("HOST", "127.0.0.1")  # Use 127.0.0.1 for browser access
    port = os.getenv("PORT", "8000")

    print(f"🚀 Starting FairLens AI server...")
    print(f"📊 App:      http://{host}:{port}/app")
    print(f"📖 API Docs: http://{host}:{port}/docs")
    print(f"⚡ Demo:     http://{host}:{port}/api/demo")
    print(f"🏥 Health:   http://{host}:{port}/health")
    print("\nPress Ctrl+C to stop\n")

    subprocess.run([
        sys.executable, "-m", "uvicorn",
        "backend.main:app",
        "--host", host,
        "--port", port,
        "--reload",
    ])


if __name__ == "__main__":
    main()
