import pandas as pd
import random

random.seed(42)

descriptions = [
    "Our latest smartphone features a stunning 6.7-inch OLED display, 5G connectivity, and a triple-camera system.",
    "The new noise-cancelling headphones offer unparalleled audio quality and comfort, perfect for long flights.",
    "How do I reset my password? Go to login page and click 'Forgot Password'.",
    "High-performance gaming laptop with RTX 4070 GPU, Intel i9 processor, and 32GB RAM.",
    "Portable SSD drive with 1TB storage and fast read speeds.",
    "Smartwatch with heart rate monitoring and GPS tracking.",
    "Benefits of cloud storage include accessibility and security.",
    "What is your return policy? 30-day money-back guarantee.",
    "How to connect Bluetooth headphones? Enable pairing mode and connect via settings.",
    "Eco-friendly water bottle keeps drinks cold for 24 hours."
]

num_rows = 50
sample_data = list(set(descriptions))  # unique entries

df = pd.DataFrame({
    'id': [f'doc_{i+1}' for i in range(len(sample_data))],
    'text': sample_data
})

# ✅ FIX: Proper CSV writing with quoting
df.to_csv("data/sample_documents.csv", index=False, quoting=1)

print("✅ Clean dataset created.")