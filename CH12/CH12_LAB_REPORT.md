# Lab Report — Chapter 12: K-Nearest Neighbors

## Test Results

```
PART 1: Features and distance
New fruit item (size, redness): [7, 5]
Distance from new fruit to first training fruit [5, 2]: 3.61
3 nearest neighbors to the new fruit:
  features=[6, 4] label=orange
  features=[7, 3] label=orange
  features=[6, 3] label=orange
Predicted label for new fruit: orange

PART 2a: Failure mode -- the wrong k
k =  1 -> predicted label: dog
k =  3 -> predicted label: cat
k = 15 -> predicted label: dog
At 1, k is mislabeled as 'dog' on top of the test point; which can control the answer. At 15, every training point is included; which makes locality irrelevant and only thinks about what classes have more members overall.

PART 2b: Failure mode -- unscaled features
Raw features (weight in grams, quality rating 1-5):
  Prediction using raw features: standard
Normalized features (0-1 scale):
  Prediction using normalized features: premium
Raw predictions has a larger weight-in-grams values than normalized predictions becuase the distance in raw predictions are decided based on weight, and the quality feature becomes irrelevant since grams and stars are not the same units.

PART 3: Same neighbors, different question -- regression
Classification and regression from the SAME k_nearest() call:
  classify(neighbors)       -> likes
  predict_rating(neighbors) -> 4.67
Predicted rating: 4.67
```

## Reflection Questions

1. **Explain k-nearest neighbors to someone who has never programmed.**
   - A k-nearest neighbor can act similarly to the quote, "You're similar to the people around you." You go around asking people for an opinion. Some people might share similar opinions to you and might recommend things they like. It is important to choose a good amount of people; asking one person is very limiting and asking multiple people might be too long. In k-nearest neighbors, it picks how many neighbors to check, calculates the distance, finds the nearest neighbor, and makes a prediction.

2. **Two classmates pick k = 1 and k = 15 on the same data and get different answers. What is each one doing wrong, or right?**
   - The student with k = 1 is capturing fine, intricate patterns in the data, and keeping track of boundaries. But, they are overfitting the model by memorizes the data rather than learning the underlying trend. As for the student with k = 15, they created a cleaner, more generalized decision boundary but underfitting the model by looking at too many neighbors and ignore important local patterns.

3. **Chapter 12 says Netflix-style recommendations work this way. Describe how someone's viewing history becomes the "features."**
   - How someone's viewing history becomes the "features" is by breaking down your history based on attributes such as genre, completion rate, speed, and how recent it was watched. Then, it uses these traits to spot patterns and create a prediction.
