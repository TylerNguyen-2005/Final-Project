"""
Lab: "You Are Your Neighbors" -- Classification, Regression, and KNN
"""

import math

FRUITS = [
    {"size": 5, "redness": 2, "label": "orange"},
    {"size": 6, "redness": 3, "label": "orange"},
    {"size": 5, "redness": 1, "label": "orange"},
    {"size": 6, "redness": 4, "label": "orange"},
    {"size": 7, "redness": 3, "label": "orange"},
    {"size": 6, "redness": 2, "label": "orange"},
    {"size": 9, "redness": 6, "label": "grapefruit"},
    {"size": 10, "redness": 7, "label": "grapefruit"},
    {"size": 9, "redness": 8, "label": "grapefruit"},
    {"size": 11, "redness": 6, "label": "grapefruit"},
    {"size": 10, "redness": 9, "label": "grapefruit"},
    {"size": 9, "redness": 7, "label": "grapefruit"},
]

# A fruit of unknown type -- this is what we want to classify.
NEW_FRUIT = {"size": 7, "redness": 5}


def extract_features(item):
    """
    Turn a fruit dict like {"size": 5, "redness": 2, "label": "orange"}
    into a plain list of numbers: [size, redness].

    This is the whole point of the chapter: a fruit becomes a point on
    a graph the moment you pull its numbers out.
    """
    size = item["size"]
    redness = item["redness"]
    return [size, redness]


def euclidean_distance(a, b):
    """
    Compute the straight-line distance between two feature lists a and b.
    Write this out yourself with a loop -- do not import a distance
    function. It is just the Pythagorean theorem generalized to more
    than two dimensions.
    """
    total = 0
    for i in range(len(a)):
        total += (a[i] - b[i]) ** 2
    return math.sqrt(total)


def k_nearest(training_set, new_item, k):
    """
    Return the k training items closest to new_item, sorted from
    nearest to farthest.
    """
    sorted_by_distance = sorted(
        training_set,
        key=lambda item: euclidean_distance(item["features"], new_item["features"]),
    )

    return sorted_by_distance[:k]


def classify(neighbors):
    """
    Majority vote: given a list of neighbor dicts (each with a "label"
    key), return the most common label.
    """
    counts = {}
    for neighbor in neighbors:
        counts[neighbor["label"]] = counts.get(neighbor["label"], 0) + 1

    best_label = None
    best_count = -1
    for label, count in counts.items():
        if count > best_count:
            best_count = count
            best_label = label
    return best_label


def predict_rating(neighbors):
    """
    Average: given a list of neighbor dicts (each with a "value" key),
    return the average of their values.
    """
    total = 0
    for neighbor in neighbors:
        total += neighbor["value"]
    
    return total / len(neighbors)


TRAINING_SET_A = [
    {"features": [1, 1], "label": "cat"},
    {"features": [1, 2], "label": "cat"},
    {"features": [2, 1], "label": "cat"},
    {"features": [1, 3], "label": "cat"},
    {"features": [3, 1], "label": "cat"},
    {"features": [2, 3], "label": "cat"},
    {"features": [3, 2], "label": "cat"},
    {"features": [2, 2], "label": "dog"},  # mislabeled outlier, right next to the test point!
    {"features": [8, 8], "label": "dog"},
    {"features": [9, 9], "label": "dog"},
    {"features": [8, 9], "label": "dog"},
    {"features": [9, 8], "label": "dog"},
    {"features": [10, 10], "label": "dog"},
    {"features": [8, 10], "label": "dog"},
    {"features": [10, 8], "label": "dog"},
]

TEST_POINT_A = {"features": [2, 2]}

RAW_DATASET_B = [
    {"features": [500, 5], "label": "premium"},
    {"features": [520, 4], "label": "premium"},
    {"features": [480, 5], "label": "premium"},
    {"features": [510, 4], "label": "premium"},
    {"features": [495, 5], "label": "premium"},
    {"features": [505, 4], "label": "premium"},
    {"features": [150, 1], "label": "standard"},
    {"features": [160, 2], "label": "standard"},
    {"features": [140, 1], "label": "standard"},
    {"features": [155, 2], "label": "standard"},
    {"features": [145, 1], "label": "standard"},
    {"features": [165, 2], "label": "standard"},
]

TEST_POINT_B = {"features": [300, 5]}


def normalize(dataset):
    """
    Rescale every feature in dataset to the 0-1 range (min-max scaling),
    so that no single feature can dominate the distance calculation just
    because of the units it happens to be measured in.
    """
    num_features = len(dataset[0]["features"])
  
    mins = []
    maxs = []
    for i in range(num_features):
        column_values = [item["features"][i] for item in dataset]
        mins.append(min(column_values))
        maxs.append(max(column_values))

    normalized = []
    for item in dataset:
        new_features = []
        for i in range(num_features):
            value = item["features"][i]
            min_val = mins[i]
            max_val = maxs[i]
            if max_val == min_val:
                scaled = 0.0
            else:
                scaled = (value - min_val) / (max_val - min_val)
            new_features.append(scaled)
        new_item = dict(item)
        new_item["features"] = new_features
        normalized.append(new_item)

    return normalized


# ---------------------------------------------------------------------------
# PART 3: Same neighbors, different question -- regression
# ---------------------------------------------------------------------------

# Each user rated 3 movies everyone has seen ("features"), plus the movie
# we want to predict ("value" = star rating 1-5). "label" is just a
# derived like/dislike bucket from that same rating, so the SAME neighbor
# list can be used for both classify() and predict_rating().
USERS = [
    {"name": "Alice", "features": [5, 2, 1], "value": 5, "label": "likes"},
    {"name": "Bob", "features": [4, 3, 2], "value": 4, "label": "likes"},
    {"name": "Carol", "features": [5, 1, 1], "value": 5, "label": "likes"},
    {"name": "Dave", "features": [2, 4, 5], "value": 2, "label": "dislikes"},
    {"name": "Eve", "features": [1, 5, 4], "value": 1, "label": "dislikes"},
    {"name": "Frank", "features": [3, 3, 3], "value": 3, "label": "dislikes"},
    {"name": "Grace", "features": [5, 2, 2], "value": 4, "label": "likes"},
    {"name": "Heidi", "features": [2, 5, 5], "value": 2, "label": "dislikes"},
    {"name": "Ivan", "features": [4, 2, 1], "value": 5, "label": "likes"},
    {"name": "Judy", "features": [1, 4, 5], "value": 1, "label": "dislikes"},
]

# Sam has rated the same 3 movies but has NOT seen the target movie yet.
TARGET_USER = {"name": "Sam", "features": [5, 2, 1]}


def recommend(user, users, k):
    """
    Predict how `user` would rate the target movie, using the k users
    in `users` whose ratings on the shared movies are most similar.
    """
    neighbors = k_nearest(users, user, k)
    return predict_rating(neighbors)


def main():
    print("PART 1: Features and distance")
    fruits_data = [
        {"features": extract_features(fruit), "label": fruit["label"]}
        for fruit in FRUITS
    ]
    new_fruit_item = extract_features(NEW_FRUIT)
    print("New fruit item (size, redness):", new_fruit_item)

    sample = fruits_data[0]
    dist = euclidean_distance(sample["features"], new_fruit_item)
    print(f"Distance from new fruit to first training fruit {sample['features']}: {dist:.2f}")

    fruit_neighbors = k_nearest(fruits_data, {"features": new_fruit_item}, 3)
    print("3 nearest neighbors to the new fruit:")
    for n in fruit_neighbors:
        print(f"  features={n['features']} label={n['label']}")

    fruit_prediction = classify(fruit_neighbors)
    print(f"Predicted label for new fruit: {fruit_prediction}")

    print("\nPART 2a: Failure mode -- the wrong k")
    for k in [1, 3, 15]:
        neighbors_a = k_nearest(TRAINING_SET_A, TEST_POINT_A, k)
        prediction_a = classify(neighbors_a)
        print(f"k = {k:2d} -> predicted label: {prediction_a}")
        
    print("At 1, k is mislabeled as 'dog' on top of the test point; which can control the answer. At 15, every training point is included; which makes locality irrelevant and only thinks about what classes have more members overall.")

    print("\nPART 2b: Failure mode -- unscaled features")
    print("Raw features (weight in grams, quality rating 1-5):")
    raw_neighbors_b = k_nearest(RAW_DATASET_B, TEST_POINT_B, 3)
    raw_prediction_b = classify(raw_neighbors_b)
    print(f"  Prediction using raw features: {raw_prediction_b}")

    # Normalize the training set together with the test point so both
    # are rescaled using the same min/max.
    combined_b = RAW_DATASET_B + [{"features": TEST_POINT_B["features"], "label": None}]
    normalized_combined_b = normalize(combined_b)
    normalized_dataset_b = normalized_combined_b[:-1]
    normalized_test_point_b = {"features": normalized_combined_b[-1]["features"]}

    print("Normalized features (0-1 scale):")
    normalized_neighbors_b = k_nearest(normalized_dataset_b, normalized_test_point_b, 3)
    normalized_prediction_b = classify(normalized_neighbors_b)
    print(f"  Prediction using normalized features: {normalized_prediction_b}")

    print("Raw predictions has a larger weight-in-grams values than normalized predictions becuase the distance in raw predictions are decided based on weight, and the quality feature becomes irrelevant since grams and stars are not the same units.")
  
    print("\nPART 3: Same neighbors, different question -- regression")
    shared_neighbors = k_nearest(USERS, TARGET_USER, 3)

    # Same neighbor list, two different endings:
    predicted_label = classify(shared_neighbors)      # classification ending
    predicted_rating = predict_rating(shared_neighbors)  # regression ending
    print("Classification and regression from the SAME k_nearest() call:")
    print(f"  classify(neighbors)       -> {predicted_label}")
    print(f"  predict_rating(neighbors) -> {predicted_rating:.2f}")

    # They have the same neighbors, but they have two different endings. demo_neighbors is classify() first to takes a majority vote, and predict_rating() after to takes an average.

    predicted_rating = recommend(TARGET_USER, USERS, 3)
    print(f"Predicted rating: {predicted_rating:.2f}")


if __name__ == "__main__":
    main()


# ---------------------------------------------------------------------------
# REFLECTION
#
# 1. If you were building a KNN recommender for restaurants, what
#    features would you extract from each restaurant?
# 2. What would go wrong if one of those features had the exact same
#    value for every restaurant in your dataset?
# ---------------------------------------------------------------------------
# To build a KNN recomender for restaurants, extract certain features such as the food, price, and location.
# If one or more features had the exact same value for every restaurant in a dataset, it can create several problems such as the distance being 0, wasted memory and time, and having no effect on rankings.
