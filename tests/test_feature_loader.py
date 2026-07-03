from src.feature_extraction.feature_loader import load_features

FOLDER = (
    r"C:\Users\Bravo\Downloads\Lunar-Ice-Detection\data"
    r"\dfsar"
)

features = load_features(FOLDER)

print("\nTotal Features :", len(features))

print("\nFeature Names:\n")

for name in features:
    print(name)