import pdfplumber
import json
import pandas as pd

pdf_path = r"D:\Coding Repositories\pokemon_project\prismatic_pop.pdf"

# --- Step 1: Extract text using pdfplumber ---
text = ""
with pdfplumber.open(pdf_path) as pdf:
    for page in pdf.pages:
        text += page.extract_text() or ""

# --- Step 2: Find JSON array in text ---
start = text.find("[")
end = text.rfind("]") + 1

if start == -1 or end == -1:
    print("❌ Could not find JSON brackets in extracted text.")
    print("Preview of extracted text:\n", text[:1000])
    raise SystemExit

json_text = text[start:end]
json_text = json_text.replace("\n", "").replace("\r", "").replace(",}", "}")

# --- Step 3: Try parsing JSON ---
try:
    data = json.loads(json_text)
except Exception as e:
    print("❌ JSON parsing failed:", e)
    print("Here’s a preview of what was extracted:\n", json_text[:1000])
    raise SystemExit

# --- Step 4: Convert to DataFrame ---
df = pd.DataFrame(data)
print("✅ Parsed JSON successfully!")
print("Columns found:", df.columns.tolist())

# --- Step 5: Clean up ---
df["Variety"] = df["Variety"].fillna("").astype(str)
df["Name"] = df.apply(
    lambda row: f"{row['SubjectName']} ({row['Variety']})" if row["Variety"] else row["SubjectName"],
    axis=1
)

# --- Step 6: Select + rename relevant columns ---
df_out = df[["CardNumber", "Name", "Grade9", "Grade10", "Total"]].copy()
df_out.rename(columns={
    "CardNumber": "CardNo",
    "Grade9": "PSA 9",
    "Grade10": "PSA 10",
    "Total": "Total Population"
}, inplace=True)

# --- Step 7: Save to CSV ---
csv_path = pdf_path.replace(".pdf", ".csv")
df_out.to_csv(csv_path, index=False, encoding="utf-8-sig")

print(f"✅ CSV saved successfully: {csv_path}")
print(df_out.head(10))
