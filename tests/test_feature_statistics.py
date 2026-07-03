from src.feature_extraction.feature_loader import load_features
from src.feature_extraction.feature_statistics import compute_statistics

FOLDER = (
    r"C:\Users\Bravo\Downloads\Lunar-Ice-Detection\data"
    r"\dfsar"
)

features = load_features(FOLDER)

stats = compute_statistics(features)

print()

for name, values in stats.items():

    print("=" * 60)

    print(name)

    for key, value in values.items():

        print(f"{key:12}: {value}")