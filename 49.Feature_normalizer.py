n = int(input("Enter number of features: "))
features = {}
for _ in range(n):
    feature = input("Enter feature name: ")
    importance = float(input(f"Enter importance for {feature}: "))
    features[feature] = importance

total_importance = sum(features.values())
normalized_features = {feature: importance / total_importance for feature, importance in features.items()}

print("\nNormalized Feature Importances:")
for feature, value in normalized_features.items():
    print(f"{feature}: {value:.4f}")
