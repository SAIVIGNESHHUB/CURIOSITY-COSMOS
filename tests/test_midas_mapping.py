from pathlib import Path

ROOT = Path(
    r"C:\Users\Bravo\Downloads\Lunar-Ice-Detection"
    r"\data\dfsar"
    r"\ch2_sar_ncls_20200906t211646562_d_fp_d18"
)

keywords = [
    "279415",
    "256",
    "2800",
    "334",
    "multilook",
    "look",
    "resample",
    "geocode",
    "ortho",
    "terrain",
    "gri",
    "sri",
    "spacing",
    "pixel",
    "line",
    "sample"
]

print("\n========== MIDAS MAPPING ==========\n")

for file in ROOT.rglob("*.txt"):

    try:

        with open(file, "r", errors="ignore") as f:

            lines = f.readlines()

        found = False

        for i, line in enumerate(lines):

            low = line.lower()

            if any(k in low for k in keywords):

                if not found:

                    print("=" * 80)
                    print(file.name)
                    found = True

                print(f"{i+1:5d}: {line.strip()}")

    except Exception:
        pass

print("\n==================================")