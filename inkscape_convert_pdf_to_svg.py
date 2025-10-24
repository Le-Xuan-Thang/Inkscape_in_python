import os
import subprocess
from pathlib import Path

# --- CONFIGURATION ---
# Folder containing your SVG files
root_dir = Path(os.getcwd())
output_folder = Path("PDFs")  # folder for PDFs
inkscape_path = r"C:\Program Files\Inkscape\bin\inkscape.exe"  # full path to Inkscape

# --- CREATE OUTPUT FOLDER IF NOT EXISTS ---
output_folder.mkdir(exist_ok=True)

# --- FIND ALL SVG FILES ---
svg_files = list(root_dir.glob("*.svg"))

if not svg_files:
    print("❌ No SVG files found in the folder.")
else:
    print(f"✅ Found {len(svg_files)} SVG file(s). Converting...\n")

# --- CONVERT EACH SVG TO PDF ---
for svg_file in svg_files:
    pdf_file = output_folder / (svg_file.stem + ".pdf")

    command = [
        inkscape_path,
        str(svg_file),
        "--export-filename=" + str(pdf_file)
    ]

    try:
        subprocess.run(command, check=True)
        print(f"✅ Converted: {svg_file.name} → {pdf_file}")
    except subprocess.CalledProcessError:
        print(f"⚠️ Failed to convert: {svg_file.name}")

print("\n🎉 Done! All PDFs are saved in:", output_folder.resolve())
