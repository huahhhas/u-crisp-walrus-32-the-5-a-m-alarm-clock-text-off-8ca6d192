import os

LINE = "5:00 a.m. Your application to stay unconscious is denied; appeals are heard in person, standing up, in the kitchen."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
