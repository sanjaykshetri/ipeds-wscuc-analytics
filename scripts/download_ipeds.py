from pathlib import Path
import requests
import zipfile
import io

RAW = Path("data/raw")
RAW.mkdir(parents=True, exist_ok=True)

# IPEDS files are distributed as ZIP files
BASE_URL = "https://nces.ed.gov/ipeds/datacenter/data"

FILES = {
    "institution": ("hd2022.zip", "hd2022.csv"),
    "enrollment": ("ef2022a.zip", "ef2022a.csv"),
    "grad_rate": ("gr2022.zip", "gr2022.csv"),
}

def download_and_extract(url: str, csv_name: str, outpath: Path) -> None:
    """Download ZIP file and extract the CSV"""
    print(f"  Downloading {url}...")
    r = requests.get(url, timeout=60)
    r.raise_for_status()
    
    # Extract CSV from ZIP
    print(f"  Extracting {csv_name}...")
    with zipfile.ZipFile(io.BytesIO(r.content)) as z:
        # Find the CSV file (case-insensitive)
        csv_files = [f for f in z.namelist() if f.lower().endswith('.csv')]
        if not csv_files:
            raise ValueError(f"No CSV found in {url}")
        
        # Extract the first CSV file
        csv_content = z.read(csv_files[0])
        outpath.write_bytes(csv_content)
    
    print(f"  ✓ Saved to {outpath}")

if __name__ == "__main__":
    print("Downloading IPEDS data files...\n")
    
    for key, (zip_name, csv_name) in FILES.items():
        url = f"{BASE_URL}/{zip_name}"
        out = RAW / csv_name
        print(f"[{key}] {zip_name}")
        try:
            download_and_extract(url, csv_name, out)
        except Exception as e:
            print(f"  ✗ Error: {e}")
            print(f"  Note: File may need manual download from IPEDS Data Center")
        print()

    print("Done.")
    print(f"\nFiles in {RAW}:")
    for f in sorted(RAW.glob("*.csv")):
        size_mb = f.stat().st_size / (1024 * 1024)
        print(f"  {f.name} ({size_mb:.1f} MB)")
