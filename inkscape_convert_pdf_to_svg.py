import os
import subprocess
from pathlib import Path

# --- CONFIGURATION ---
root_dir = Path(os.getcwd())
output_folder = Path("SVGs")  # folder for SVGs
inkscape_path = r"C:\Program Files\Inkscape\bin\inkscape.exe"  # path to Inkscape

# --- CREATE OUTPUT FOLDER IF NOT EXISTS ---
output_folder.mkdir(exist_ok=True)

# --- FIND ALL PDF FILES ---
pdf_files = list(root_dir.glob("*.pdf"))

if not pdf_files:
    print("❌ No PDF files found in the folder.")
else:
    print(f"✅ Found {len(pdf_files)} PDF file(s). Converting...\n")

# --- CONVERT EACH PDF TO SVG ---
for pdf_file in pdf_files:
    svg_file = output_folder / (pdf_file.stem + ".svg")

    command = [
        inkscape_path,
        str(pdf_file),
        "--export-type=svg",
        "--export-filename=" + str(svg_file)
    ]

    try:
        subprocess.run(command, check=True)
        print(f"✅ Converted: {pdf_file.name} → {svg_file}")
    except subprocess.CalledProcessError:
        print(f"⚠️ Failed to convert: {pdf_file.name}")

print("\n🎉 Done! All SVGs are saved in:", output_folder.resolve())
