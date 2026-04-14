import os

os.system("python scripts/generate_data.py")
os.system("python scripts/embed_data.py")
os.system("python scripts/ingest_data.py")

print("✅ Setup complete. Run API or query script.")