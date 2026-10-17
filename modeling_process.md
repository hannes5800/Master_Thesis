# Section 7 reference guide: from raw predictors to model comparison

Your code is not the problem. The difficulty comes from the fact that scikit-learn represents an entire machine-learning procedure through several nested objects. Once the distinction between a **blueprint**, a **fitted object**, a **transformation**, and a **model** is clear, Sections 7.2–7.5 become much easier to follow.

The central idea is:

```text
Raw predictor table
→ prepare the predictors
→ fit a model
→ produce scores
→ evaluate those scores
```

During spatial cross-validation, that sequence is repeated separately for every model configuration and every fold:

```text
Training part of one spatial fold
→ learn preprocessing rules from training rows
→ prepare the training rows
→ fit the model

Validation part of the same fold
→ apply the already learned preprocessing rules
→ produce validation scores
→ calculate Average Precision and ROC-AUC
```

The validation rows never help determine the preprocessing rules or fit the model. This separation is essential because learning preprocessing from validation or test data would leak information and make the reported performance too optimistic. Scikit-learn specifically recommends pipelines for keeping these steps together and preventing such leakage. ([Scikit-learn][1])

---

## 1. Essential vocabulary

### Object

An **object** is a Python instance that stores instructions and settings.

For example:

```python
RobustScaler()
```

creates a scaler object. At this point, it does not know anything about your data.

Similarly:

```python
LogisticRegression(C=0.1)
```

creates a logistic-regression object with a particular setting. It has not yet learned coefficients.

Objects before fitting are best understood as **blueprints**.

### `fit`

`fit` means:

> Learn whatever needs to be learned from the supplied training data.

Different objects learn different things:

| Object              | What it learns during `fit`                  |
| ------------------- | -------------------------------------------- |
| `SimpleImputer`     | median or another replacement value          |
| `RobustScaler`      | median and interquartile range               |
| `OneHotEncoder`     | observed categories and which are infrequent |
| Logistic regression | coefficients and intercept                   |
| Random Forest       | tree structures and split thresholds         |
| Gradient boosting   | a sequence of tree structures                |

### `transform`

`transform` means:

> Apply previously learned preparation rules to data.

A fitted scaler does not calculate a new median for every dataset. It applies the median and interquartile range it learned during `fit`.

### `fit_transform`

This is essentially:

```text
fit
→ immediately transform the same data
```

It is commonly used on training data.

### `predict_proba`

For a classifier, `predict_proba` returns estimated class scores. We use the positive-class score:

```python
pipeline.predict_proba(X)[:, 1]
```

For this thesis, those values are interpreted as **relative fossil-potential scores**, not as literal calibrated probabilities that a fossil exists in a cell.

### Parameter and hyperparameter

These terms are often confused.

A **learned parameter** is determined from the training data:

```text
logistic-regression coefficient
tree split
training median
encoded category list
```

A **hyperparameter** is selected before fitting:

```text
C
maximum tree depth
minimum leaf size
learning rate
number of boosting iterations
class-weight option
```

Cross-validation helps us choose hyperparameters. Fitting determines the learned parameters.

---

# 2. Section 7.2: what preprocessing means

**Preprocessing** means converting the original predictor table into a numerical representation that the models can use reliably.

Your original predictor matrix has 27 columns, but those columns are not all of the same type:

```text
6 numerical predictors
20 binary predictors
1 categorical predictor
```

They therefore cannot all be prepared in exactly the same way.

## 2.1 Is “imputation” a normal term?

Yes. **Imputation** is the standard machine-learning term for systematically replacing missing values.

It does not mean inventing fossil records or changing the response variable. It means applying a predefined rule to missing predictor entries.

A clear first use in the thesis could be:

> Missing numerical values were handled through median imputation, meaning that they were replaced by the median learned from the corresponding training data.

After defining it once, using “imputation” is appropriate and professionally precise. Scikit-learn itself uses `SimpleImputer` for replacing missing values with statistics such as the mean or median, or with a fixed value. ([Scikit-learn][2])

---

## 2.2 The numerical preprocessing pipeline

Your numerical branch is:

```python
numeric_preprocessor = Pipeline([
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", RobustScaler())
])
```

This is a sequence:

```text
numerical columns
→ replace missing values
→ scale the completed values
```

The order matters. The scaler should receive complete numerical values rather than values containing gaps.

### Step 1: median imputation

Suppose a geological-age predictor contains:

```text
145, 160, missing, 152, 2500
```

The missing value is replaced by the median learned from the training fold.

The median is preferable to the mean here because the geological ages have strongly skewed distributions and some exceptionally old values. A value such as 2,500 or 4,000 Ma can strongly affect the mean but usually has much less influence on the median.

The replacement value is recalculated separately inside every cross-validation training fold. The validation rows never contribute to it.

It is also relevant that your earlier analysis established that the two age fields are missing together and that these rows also lack the interval name. The categorical `__missing__` indicator therefore preserves information that the geological age information was unavailable. A separate numerical missingness indicator is consequently not essential in the current setup.

---

## 2.3 Why scaling is needed

The numerical predictors use very different units and ranges:

```text
longitude and latitude → degrees
unit and lithology counts → small integers
geological ages → hundreds or thousands of millions of years
```

Without scaling, a logistic-regression coefficient attached to an age measured in thousands would operate on a very different numerical scale than a coefficient attached to a count ranging from one to fourteen.

This matters particularly because logistic regression is regularized. Regularization penalizes the sizes of coefficients. When predictor scales differ greatly, the penalty does not affect their coefficients in a comparable manner. Scikit-learn notes that linear-model regularization commonly requires features to have comparable scales. ([Scikit-learn][3])

Scaling does **not** mean that age becomes scientifically comparable with longitude. Their scientific meanings remain different. Scaling only changes their numerical units for the model.

---

## 2.4 StandardScaler, MinMaxScaler, and RobustScaler

The three scalers have related purposes but use different reference statistics.

### StandardScaler

Conceptually:

[
x_{\text{scaled}} = \frac{x-\text{mean}}{\text{standard deviation}}
]

A value of zero represents the training mean. StandardScaler is widely used, but its mean and standard deviation can be strongly affected by extreme values. ([Scikit-learn][3])

### MinMaxScaler

Conceptually:

[
x_{\text{scaled}} = \frac{x-\min(x)}{\max(x)-\min(x)}
]

The training minimum becomes zero and the training maximum becomes one.

This is easy to interpret, but one exceptionally large value determines the upper endpoint. Most ordinary values can then become compressed into a narrow part of the zero-to-one range. Scikit-learn explicitly notes that MinMaxScaler does not reduce the influence of outliers; it simply maps the observed minimum and maximum to the requested range. ([Scikit-learn][4])

### RobustScaler

Conceptually:

[
x_{\text{scaled}}
=================

\frac{x-\text{median}}{Q_3-Q_1}
]

Here, (Q_3-Q_1) is the interquartile range: the width of the middle 50% of the training values.

After transformation:

* zero approximately represents the training median;
* one represents one training interquartile range above the median;
* negative values are below the median.

RobustScaler learns the median and interquartile range from the training data and is designed to be less strongly affected by extreme observations than mean-and-standard-deviation scaling. ([Scikit-learn][5])

### Why RobustScaler is defensible here

The geological age variables are strongly right-skewed and include very old values. RobustScaler uses statistics that describe the central part of the distribution rather than allowing the oldest observations to determine most of the scale.

This does not mean StandardScaler would be an invalid choice. The distinction is:

```text
StandardScaler
→ good general default
→ most natural for reasonably symmetric distributions
→ sensitive to extreme values

RobustScaler
→ useful when distributions are skewed or contain extremes
→ uses median and middle 50%
```

Our choice follows from the predictor inspection rather than from a rule that RobustScaler is always superior.

RobustScaler also does not:

* remove extreme geological ages;
* cap their values;
* force the distribution to become normal;
* map everything into the range zero to one.

The old geological observations remain old; their numerical representation is simply less dominated by the largest values.

### Why scale all six numerical predictors?

Coordinates do not have the same extreme-value problem as geological ages. They are included in the same numerical branch because a common numerical preprocessing route is simpler, reproducible, and suitable for logistic regression.

Scaling is mostly important for logistic regression. Tree models do not rely on coefficient magnitudes in the same way. Nevertheless, RobustScaler preserves the order of values, so a higher age remains higher and a more eastern longitude remains more eastern. That means the information required for tree splits is retained.

Using one common representation also ensures that all three model families receive the same underlying information.

---

## 2.5 The binary branch

The binary branch is:

```python
(
    "binary",
    "passthrough",
    FINAL_BINARY_PREDICTOR_COLUMNS
)
```

`passthrough` means:

> Include these columns in the output without changing them.

It does not mean that the binary columns disappear.

The Boolean values effectively enter the model as zero and one:

```text
False → 0
True  → 1
```

They do not require missing-value handling because they are complete. They do not require scaling because zero and one already form a compact, consistent numerical range.

They are nevertheless counted among the final model-input features because they remain columns in the final matrix. Scikit-learn’s `ColumnTransformer` explicitly supports passing selected columns through unchanged. ([Scikit-learn][6])

---

## 2.6 The categorical preprocessing pipeline

The categorical branch is:

```python
categorical_preprocessor = Pipeline([
    (
        "imputer",
        SimpleImputer(
            strategy="constant",
            fill_value="__missing__"
        )
    ),
    (
        "encoder",
        OneHotEncoder(
            handle_unknown="infrequent_if_exist",
            min_frequency=10,
            sparse_output=False
        )
    )
])
```

It performs two steps.

### Step 1: explicit missing category

A missing interval name becomes:

```text
__missing__
```

It is not replaced by a real interval such as Jurassic or Cretaceous.

That distinction is important:

```text
median numerical replacement
→ supplies a usable numerical value

explicit categorical missing label
→ preserves “no interval name was available” as its own state
```

The model can therefore learn whether missing interval information is associated with lower or higher scores.

### Step 2: one-hot encoding

Models generally need numerical inputs. One-hot encoding converts one categorical column into several binary columns.

For example:

| Interval value | Jurassic | Cretaceous | Triassic |
| -------------- | -------: | ---------: | -------: |
| Jurassic       |        1 |          0 |        0 |
| Triassic       |        0 |          0 |        1 |

Scikit-learn’s `OneHotEncoder` creates a binary output column for each retained category. ([Scikit-learn][7])

### Why group rare categories?

A category found in only one or two training cells provides very little evidence from which to estimate a reliable separate model effect.

With:

```python
min_frequency=10
```

categories occurring fewer than ten times in the current training partition are combined into one infrequent category. A category occurring exactly ten times remains separate.

This reduces:

* very weakly supported columns;
* unnecessary dimensionality;
* unstable effects for extremely uncommon interval names.

The value ten is a pragmatic modeling threshold, not a geological law. It is defensible because it requires a minimum amount of training support while retaining most interval detail.

Scikit-learn groups categories below `min_frequency` into one infrequent output category. ([Scikit-learn][8])

### What happens to a new category?

Suppose an interval name occurs in validation data but was absent from that fold’s training data.

Without special handling, the encoder could raise an error because it does not recognize the category.

With:

```python
handle_unknown="infrequent_if_exist"
```

the new category is assigned to the infrequent-category column when such a column exists. It does not receive a new validation-specific column. This is another reason the training representation remains protected from validation information. ([Scikit-learn][7])

---

## 2.7 What the ColumnTransformer does

`model_preprocessor` is a `ColumnTransformer`.

It applies different preparation rules **in parallel**:

```text
6 numerical columns
→ median imputation
→ RobustScaler
                         \
20 binary columns         \
→ passthrough              → combine into one numerical matrix
                          /
1 categorical column     /
→ missing label
→ rare-category grouping
→ one-hot encoding
```

The input has 27 columns. The first checked fold produced:

```text
6 processed numerical columns
20 unchanged binary columns
68 encoded interval columns
--------------------------------
94 model-input columns
```

The number of encoded interval columns can vary slightly between folds because each training fold can contain a somewhat different set of categories and category frequencies.

That is not an inconsistency. Every fold fits a completely new model. Within one fold, the training and validation data always receive exactly the same fitted encoding.

The `ColumnTransformer` exists specifically for datasets where different groups of columns require different transformations. ([Scikit-learn][9])

---

# 3. Why there are pipelines in both 7.2 and 7.5

This is probably the most important conceptual distinction.

## 3.1 The small preprocessing pipelines

In Section 7.2, a pipeline means:

> Apply several transformations in a particular order to one predictor group.

For the numerical branch:

```text
missing-value handling
→ scaling
```

For the categorical branch:

```text
missing-category handling
→ one-hot encoding
```

These are **internal preprocessing pipelines**.

## 3.2 The complete model pipelines

In Section 7.5, the full pipeline is:

```python
Pipeline([
    ("preprocessor", clone(model_preprocessor)),
    ("model", clone(estimator))
])
```

This means:

```text
all raw predictor columns
→ complete ColumnTransformer
→ chosen model
```

It connects predictor preparation and model fitting into one object.

Therefore, the nesting is:

```text
Complete model pipeline
│
├── Preprocessor: ColumnTransformer
│   │
│   ├── Numerical pipeline
│   │   ├── SimpleImputer
│   │   └── RobustScaler
│   │
│   ├── Binary passthrough
│   │
│   └── Categorical pipeline
│       ├── SimpleImputer
│       └── OneHotEncoder
│
└── Classifier
    ├── Logistic regression
    ├── Random Forest
    └── Histogram gradient boosting
```

A scikit-learn `Pipeline` is a sequence of transformers followed, optionally, by a final predictive estimator. Its purpose includes fitting and cross-validating the complete sequence together. ([Scikit-learn][10])

---

## 3.3 What happens when the full pipeline is fitted

Suppose we execute:

```python
pipeline.fit(X_training, y_training)
```

Internally, the pipeline performs approximately:

```text
1. Fit the numerical missing-value handler on X_training
2. Replace missing numerical values in X_training

3. Fit RobustScaler on the completed training values
4. Scale the numerical training values

5. Pass through the binary training values

6. Fit the categorical missing-value handler
7. Replace missing categorical entries

8. Fit OneHotEncoder
9. Encode the categorical training values

10. Combine all prepared columns

11. Fit the classifier on the combined matrix and y_training
```

Then:

```python
pipeline.predict_proba(X_validation)
```

performs:

```text
1. Use the already learned numerical medians
2. Use the already learned scaling statistics
3. Pass through the binary columns
4. Use the already learned categorical rules
5. Use the already learned encoded category structure
6. Pass the prepared validation matrix to the fitted classifier
7. Return positive-class scores
```

No part is refitted on the validation data.

That is the main reason for the complete pipeline.

Without it, it would be easy to accidentally write:

```python
model_preprocessor.fit(X_development)
```

before cross-validation. That would let every validation fold influence the medians, scaling statistics, category frequencies, and encoded feature structure. Even though the target labels were not used, that would still be information leakage. ([Scikit-learn][1])

---

## 3.4 What `clone` means

`clone` creates a fresh, unfitted object with the same settings.

For example:

```python
clone(model_preprocessor)
```

copies:

```text
median strategy
RobustScaler choice
minimum frequency of 10
unknown-category handling
selected column names
```

It does not copy learned medians, category lists, or scaling statistics.

This ensures that each model family and each cross-validation fit starts from a clean blueprint.

---

# 4. Section 7.3: how model quality is measured

The models produce continuous scores. We need metrics that evaluate whether positive cells receive higher scores than background-candidate cells.

## 4.1 Why accuracy is unsuitable

Approximately 97.7% of the development cells are background candidates.

A classifier that predicts every cell as background would therefore have very high accuracy, despite finding no fossil-positive cells.

Accuracy would answer:

> How often was the final zero-or-one class prediction correct?

That is not the primary scientific question here.

The intended output is a ranked fossil-potential surface, so ranking metrics are more appropriate.

---

## 4.2 Precision and recall

At any chosen score threshold:

[
\text{precision}
================

\frac{\text{positive cells above the threshold}}
{\text{all cells above the threshold}}
]

Precision asks:

> Among cells identified as high scoring, how many are positive?

Recall asks:

> Of all positive cells, how many received scores above the threshold?

A very high threshold may produce high precision but low recall. A lower threshold may find more positive cells but include more background cells.

---

## 4.3 Average Precision

Average Precision summarizes precision and recall over the range of possible score thresholds. It rewards models that place positive cells toward the top of the ranked list. Scikit-learn calculates AP as a recall-weighted average of precision values over thresholds. ([Scikit-learn][11])

In this project:

```text
low AP
→ positive cells are poorly separated from background candidates

high AP
→ positive cells are concentrated near the top of the score ranking
```

Average Precision is affected by the positive-class frequency. With only about 2.27% positive cells, the no-skill reference is near that level. Therefore, an AP value should be interpreted relative to the baseline rather than against an arbitrary value such as 0.5.

---

## 4.4 ROC-AUC

ROC-AUC can be interpreted as the probability that a randomly chosen positive cell receives a higher score than a randomly chosen background-candidate cell.

A value near:

```text
0.5 → no ranking ability
1.0 → perfect ranking
```

ROC-AUC is useful, but it can appear relatively strong in imbalanced datasets because it considers performance across the large negative class. It is therefore secondary to Average Precision in this study. Scikit-learn computes ROC-AUC directly from continuous prediction scores. ([Scikit-learn][12])

---

## 4.5 Why mean and standard deviation are both reported

Every configuration produces five AP values and five ROC-AUC values, one from each spatial validation fold.

We report:

```text
fold-specific values
mean across folds
standard deviation across folds
```

The mean represents average spatial-validation performance.

The standard deviation shows whether that performance is stable across regions. Two configurations may have the same mean, but one may perform consistently while another performs very well in some regions and poorly in others.

---

# 5. Section 7.4: what the model families do

## 5.1 DummyClassifier

The dummy model ignores all predictor values.

With:

```python
DummyClassifier(strategy="prior")
```

it learns only the class proportions in the training fold and returns the same positive-class score for every validation row. It is therefore incapable of ranking one cell above another. Scikit-learn describes it as a baseline that ignores the input features and, with the `prior` strategy, returns the empirical training-class distribution through `predict_proba`. ([Scikit-learn][13])

Because every validation cell receives the same score:

```text
ROC-AUC → 0.5
Average Precision → validation-fold positive share
```

The baseline answers:

> Do the real models learn anything useful from the predictors?

It is not eligible for final selection.

Technically, the dummy model does not need preprocessing because it ignores `X`. We still place it inside a pipeline so that it follows the same evaluation interface as the real models. Its results remain independent of the transformed predictor values.

---

## 5.2 Logistic regression

Logistic regression first forms a weighted sum:

[
z
=

\beta_0
+
\beta_1x_1
+
\beta_2x_2
+\dots+
\beta_px_p
]

It then converts that value into a score between zero and one.

Each prepared model-input column receives a coefficient:

```text
scaled latitude → coefficient
scaled geological age → coefficient
sedimentary indicator → coefficient
Jurassic indicator → coefficient
```

It is called a linear model because each input contributes additively through one coefficient. It does not automatically create complex interactions such as:

```text
Jurassic
AND sedimentary
AND located within one particular longitude range
```

unless those interactions are explicitly supplied as features.

Logistic regression is regularized by default in scikit-learn. ([Scikit-learn][14])

### What `C` means

`C` is the inverse regularization strength:

```text
small C
→ stronger regularization
→ coefficients are constrained more strongly
→ simpler, less flexible model

large C
→ weaker regularization
→ coefficients may become larger
→ more flexible fit
```

Scikit-learn defines smaller `C` values as stronger regularization. ([Scikit-learn][14])

Your values:

```python
[0.01, 0.1, 0.3, 1.0, 3.0, 10.0]
```

cover several orders of magnitude, from strong to weak regularization.

---

## 5.3 Random Forest

A Random Forest fits many decision trees.

Each tree is trained using:

* a resampled version of the training rows;
* a restricted subset of predictors considered at each split.

The final prediction is obtained by averaging the predictions of the trees. This reduces dependence on the peculiarities of one individual tree. ([Scikit-learn][15])

The main settings have these meanings:

### `n_estimators=400`

The forest contains 400 trees.

More trees generally make the averaged prediction less dependent on random variation, but they also require more computation. We fixed this value rather than treating it as another tuning dimension.

### `max_depth`

This limits how many successive splits a tree can make.

```text
smaller depth
→ simpler trees
→ broader patterns

greater or unrestricted depth
→ more detailed patterns
→ greater risk of fitting local noise
```

### `min_samples_leaf`

This is the minimum number of training observations allowed in a final tree leaf.

```text
1
→ leaves may describe very small groups

20
→ every prediction region must be supported by more observations
→ smoother model
```

### `max_features`

This controls how many candidate predictors a tree considers at each split.

Restricting the number creates diversity among trees. A forest benefits when its trees do not all make exactly the same decisions.

---

## 5.4 Histogram gradient boosting

Gradient boosting also uses decision trees, but it builds them sequentially rather than independently.

Conceptually:

```text
first tree
→ creates an initial model

second tree
→ focuses on remaining errors

third tree
→ further improves the current model

and so on
```

The histogram implementation first groups continuous predictor values into ordered bins, allowing efficient training. Scikit-learn describes it as faster than conventional gradient boosting for datasets with at least around 10,000 observations. ([Scikit-learn][16])

### `learning_rate`

This controls how much each new tree changes the current model.

```text
small learning rate
→ each tree makes a small correction
→ often requires more iterations

larger learning rate
→ each tree makes a stronger correction
→ may fit faster but can become too aggressive
```

### `max_iter`

This is the number of boosting rounds.

The learning rate and number of iterations must be interpreted together:

```text
small learning rate + more iterations
large learning rate + fewer iterations
```

can sometimes represent similar overall levels of adjustment.

### `max_leaf_nodes`

This controls the complexity of each tree.

More leaves allow more detailed nonlinear relationships and interactions.

### `min_samples_leaf`

As with Random Forest, this controls how much training support each terminal region requires.

### `l2_regularization`

This penalizes large leaf effects and can make the boosted model less extreme.

### Why `early_stopping=False`

By default, histogram gradient boosting may create an additional internal validation subset when the sample is sufficiently large. In our setup, that would introduce a random internal validation mechanism inside each already defined spatial-training fold. We disable it so that `max_iter` is controlled explicitly and all performance evaluation remains based on the predefined spatial folds. Scikit-learn’s automatic early stopping is enabled for datasets larger than 10,000 rows unless explicitly disabled. ([Scikit-learn][16])

---

# 6. What class weighting does

Your positive class is uncommon. Without class weighting, every training row has equal influence.

With balanced weighting:

```text
errors on positive cells
→ receive greater influence

errors on background cells
→ receive less influence per individual row
```

This does not:

* remove background cells;
* duplicate positive cells;
* change the validation labels;
* directly change how AP or ROC-AUC is calculated.

It only changes the model-fitting objective.

For logistic regression and histogram gradient boosting, `"balanced"` derives weights inversely from the class frequencies in the current training data. ([Scikit-learn][14])

For Random Forest:

```python
class_weight="balanced_subsample"
```

recalculates class weights separately from each tree’s bootstrap sample. ([Scikit-learn][15])

Class weighting is not automatically better. It can help a model pay more attention to positive cells, but it can also produce poorer rankings or overly extreme scores. That is why weighted and unweighted versions are compared through the same cross-validation process.

Because class weighting changes the meaning and spread of model scores, another reason not to interpret the outputs as literal fossil-occurrence probabilities is introduced. Their main role remains ranking relative potential.

---

# 7. Section 7.5: pipelines and hyperparameter configurations

By the end of 7.5, we have still not performed the full model comparison.

We have created three kinds of objects.

## 7.1 Estimator blueprints

```python
CANDIDATE_ESTIMATORS
```

contains unfitted versions of:

```text
LogisticRegression
RandomForestClassifier
HistGradientBoostingClassifier
```

They define general model settings such as the random seed and maximum iteration behavior.

## 7.2 Complete pipeline blueprints

```python
CANDIDATE_PIPELINES
```

combines:

```text
preprocessor
→ candidate classifier
```

Each candidate therefore represents a complete executable workflow rather than just an isolated algorithm.

## 7.3 Hyperparameter dictionaries

A configuration might look conceptually like:

```python
{
    "model__C": 0.1,
    "model__class_weight": "balanced"
}
```

The double underscore means:

```text
model__C
│      │
│      └── change the C parameter
│
└── inside the pipeline step named "model"
```

Pipelines use this `step__parameter` naming convention so parameters inside nested objects can be set during tuning. ([Scikit-learn][17])

---

## 7.4 ParameterGrid

For logistic regression:

```text
6 C values
× 2 class-weight options
= 12 configurations
```

This is small enough to evaluate completely.

`ParameterGrid` creates every possible combination from the supplied discrete values in a deterministic order. ([Scikit-learn][18])

---

## 7.5 ParameterSampler

The Random Forest and gradient-boosting spaces are larger:

```text
Random Forest
36 possible configurations
→ 18 selected

Histogram gradient boosting
324 possible configurations
→ 24 selected
```

`ParameterSampler` selects a fixed number of combinations. Because all supplied values are finite lists, the combinations are sampled without replacement. The fixed random seed makes the selected configuration lists reproducible. ([Scikit-learn][19])

This is not claiming that the best possible setting among all imaginable values will certainly be found.

Instead, it means:

> Several defensible levels of model complexity and class weighting are compared within a computational budget suitable for the thesis hardware.

That is a normal and transparent experimental design.

---

# 8. What one complete cross-validation fit will look like

Consider the first spatial split:

```text
22,861 training rows
5,775 validation rows
```

For one logistic-regression configuration, the following happens:

```text
1. Clone the complete pipeline

2. Set the selected hyperparameters
   example: C=0.1 and class_weight="balanced"

3. Fit the pipeline on the 22,861 training rows
   a. learn numerical medians
   b. learn numerical scaling statistics
   c. learn categorical missing and rarity rules
   d. learn encoded categories
   e. transform the training predictors
   f. fit logistic-regression coefficients

4. Pass the 5,775 validation rows into the fitted pipeline
   a. apply the training medians
   b. apply the training scaling statistics
   c. apply the training categorical encoding
   d. produce positive-class scores

5. Calculate validation Average Precision

6. Calculate validation ROC-AUC

7. Store the results
```

Then the same configuration is evaluated on folds 1, 2, 3, and 4.

The result is:

```text
5 AP values
5 ROC-AUC values
```

The mean and standard deviation are calculated.

Then the entire process starts again for the next configuration.

Your current workload is:

```text
12 logistic-regression configurations × 5 folds = 60 fits
18 Random Forest configurations × 5 folds = 90 fits
24 gradient-boosting configurations × 5 folds = 120 fits
1 baseline × 5 folds = 5 fits
--------------------------------------------------------------
275 complete pipeline fits
```

Every one of those 275 fits learns its own training-fold preprocessing rules. There is no single globally fitted preprocessor reused during cross-validation.

---

# 9. Why the spatial folds matter in this process

Ordinary random cross-validation could place neighboring grid cells in both training and validation data. Since nearby cells often share spatial and geological characteristics, the model might appear successful partly because it has already seen very similar locations.

Your spatial-block folds keep each block together. `StratifiedGroupKFold` attempts to preserve class proportions while ensuring that each group appears in validation exactly once and does not overlap between training and validation within a split. ([Scikit-learn][20])

Therefore, the validation question is closer to:

> Can this fitted workflow rank fossil-positive cells in spatial blocks that were not used for fitting?

It remains less strict than the final southern held-out region, because one validation fold can contain several separated blocks and there is no spatial buffer. That is why the contiguous southern region remains untouched for final evaluation.

---

# 10. What will happen after Section 7

Section 7 defines the experimental protocol.

## Section 8

Section 8 will execute the spatial cross-validation comparison:

```text
evaluate baseline
→ evaluate all candidate configurations
→ compare fold results
→ select configuration by mean Average Precision
```

The held-out southern region remains unused.

After selection, the chosen pipeline will be fitted again using **all 28,636 development rows**. At that point:

* preprocessing rules are learned from the complete development region;
* the final model parameters are learned from the complete development region.

## Section 9

Only then is the selected fitted workflow applied to the held-out southern test region.

The test result is reported once. It is not used to change:

* preprocessing;
* predictors;
* hyperparameters;
* class weighting;
* model family;
* metric choice.

In examination terms:

```text
spatial cross-validation
→ practice examinations used for model selection

held-out southern region
→ final examination used once
```

---

# 11. Why the current setup is defensible

The choices are not presented as universally optimal. They are defensible because each follows from the data or study objective:

```text
Median imputation
→ numerical missingness is limited
→ age distributions contain extreme values
→ median is resistant to those extremes

RobustScaler
→ numerical ranges differ strongly
→ geological ages are skewed
→ logistic regression benefits from comparable scales

Explicit missing interval category
→ missingness is retained as information
→ no real geological category is invented

Rare-category grouping
→ extremely uncommon intervals have little training support
→ reduces unstable encoded columns

Pipelines
→ preprocessing and model fitting stay connected
→ every training fold learns its own preparation rules
→ reduces leakage risk

Average Precision
→ positive cells are uncommon
→ ranking positives near the top is central

Spatial cross-validation
→ nearby cells should not be treated as independent random observations

Dummy baseline
→ establishes performance without predictor information

Three model families
→ linear, averaged-tree, and boosted-tree relationships are compared

Class-weight alternatives
→ imbalance handling is tested rather than assumed

Compact parameter search
→ covers meaningful complexity levels
→ remains reproducible and laptop-feasible

Held-out southern test
→ provides a final regional transfer assessment
```

The scientific strength comes from connecting these decisions into one controlled experiment.

---

## Compact memory aid

```text
Transformer
→ learns how to change X
→ has fit and transform

Classifier
→ learns how X relates to y
→ has fit and predict/predict_proba

ColumnTransformer
→ sends different columns through different preparation routes
→ combines their outputs

Pipeline
→ connects preparation and prediction in the correct order

Cross-validation
→ repeatedly fits fresh pipelines on training folds
→ evaluates them on unseen validation folds

Hyperparameter search
→ compares predefined model settings

Model selection
→ uses mean spatial-CV Average Precision

Final test
→ applies the selected workflow once to the held-out south
```

The shortest summary of the entire process is:

> **Section 7 builds and freezes the complete modeling recipe. Section 8 repeatedly executes that recipe on the development-region spatial folds. Section 9 gives the selected recipe one final test on the untouched southern region.**

[1]: https://scikit-learn.org/stable/common_pitfalls.html "12. Common pitfalls and recommended practices — scikit-learn 1.9.0 documentation"
[2]: https://scikit-learn.org/stable/modules/generated/sklearn.impute.SimpleImputer.html?utm_source=chatgpt.com "SimpleImputer — scikit-learn 1.9.0 documentation"
[3]: https://scikit-learn.org/stable/modules/generated/sklearn.preprocessing.StandardScaler.html?utm_source=chatgpt.com "StandardScaler — scikit-learn 1.9.0 documentation"
[4]: https://scikit-learn.org/stable/modules/generated/sklearn.preprocessing.MinMaxScaler.html?utm_source=chatgpt.com "MinMaxScaler — scikit-learn 1.9.0 documentation"
[5]: https://scikit-learn.org/stable/modules/generated/sklearn.preprocessing.RobustScaler.html "RobustScaler — scikit-learn 1.9.0 documentation"
[6]: https://scikit-learn.org/stable/modules/generated/sklearn.compose.make_column_transformer.html?utm_source=chatgpt.com "make_column_transformer — scikit-learn 1.9.0 documentation"
[7]: https://scikit-learn.org/stable/modules/generated/sklearn.preprocessing.OneHotEncoder.html?utm_source=chatgpt.com "OneHotEncoder — scikit-learn 1.9.0 documentation"
[8]: https://scikit-learn.org/stable/modules/preprocessing.html?utm_source=chatgpt.com "8.3. Preprocessing data — scikit-learn 1.9.0 documentation"
[9]: https://scikit-learn.org/stable/auto_examples/compose/plot_column_transformer.html?utm_source=chatgpt.com "Column Transformer with Heterogeneous Data Sources — scikit-learn 1.9.0 documentation"
[10]: https://scikit-learn.org/stable/getting_started.html?utm_source=chatgpt.com "Getting Started — scikit-learn 1.9.0 documentation"
[11]: https://scikit-learn.org/stable/modules/generated/sklearn.metrics.average_precision_score.html "average_precision_score — scikit-learn 1.9.0 documentation"
[12]: https://scikit-learn.org/stable/modules/generated/sklearn.metrics.roc_auc_score.html?utm_source=chatgpt.com "roc_auc_score — scikit-learn 1.9.0 documentation"
[13]: https://scikit-learn.org/stable/modules/generated/sklearn.dummy.DummyClassifier.html "DummyClassifier — scikit-learn 1.9.0 documentation"
[14]: https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.LogisticRegression.html "LogisticRegression — scikit-learn 1.9.0 documentation"
[15]: https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.RandomForestClassifier.html "RandomForestClassifier — scikit-learn 1.9.0 documentation"
[16]: https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.HistGradientBoostingClassifier.html "HistGradientBoostingClassifier — scikit-learn 1.9.0 documentation"
[17]: https://scikit-learn.org/stable/modules/generated/sklearn.pipeline.Pipeline "Pipeline — scikit-learn 1.9.0 documentation"
[18]: https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.ParameterGrid.html "ParameterGrid — scikit-learn 1.9.0 documentation"
[19]: https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.ParameterSampler.html "ParameterSampler — scikit-learn 1.9.0 documentation"
[20]: https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.StratifiedGroupKFold.html "StratifiedGroupKFold — scikit-learn 1.9.0 documentation"


---------------------------------------------------------------------------

# 8.1 Explanation

Yes, it is related to thresholds—but **Average Precision does not use one fixed threshold**. It summarizes what happens as the score threshold is moved from high to low.

A threshold is simply a cutoff:

> Treat every cell with a score at or above this value as selected.

Suppose a validation fold contains 100 cells:

```text
10 positive cells
90 background cells
```

The validation positive rate is therefore:

```text
10 / 100 = 0.10
```

Now assume the Dummy classifier gives every cell the same score of `0.08`.

There are only two meaningful threshold situations:

| Threshold          | Selected cells | Recall |       Precision |
| ------------------ | -------------: | -----: | --------------: |
| Above `0.08`       |              0 |      0 |  not meaningful |
| At or below `0.08` |        all 100 |      1 | 10 / 100 = 0.10 |

Once the threshold reaches the shared score, **all cells enter the selected group at the same time**. The model finds all 10 positives, so recall becomes 1, but it also selects all 90 background cells. Precision is therefore simply the proportion of positives in the validation data:

[
\text{Precision}=\frac{10}{100}=0.10
]

Average Precision summarizes the precision obtained as recall increases. Here, recall makes only one meaningful jump—from 0 to 1—and the precision during that jump is `0.10`. Therefore:

[
\text{Average Precision}=0.10
]

So, in your results:

```text
all validation cells receive the same score
→ the model can only select none or all
→ selecting all gives precision equal to the validation positive rate
→ Average Precision equals the validation positive rate
```

One important distinction:

```text
constant model score
= training positive rate

Average Precision
= validation positive rate
```

For fold 0, the model assigned every cell `0.023096`, learned from the training data. Its Average Precision was `0.021126`, because 2.1126% of the validation cells were positive.