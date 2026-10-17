Yes: **each development cell belongs to exactly one spatial block**, and each block belongs to exactly one cross-validation fold.

The confusing part is that a block has one permanent fold assignment, but its cells are used for training in four rounds and validation in one round.

## Why the blocks exist

Without blocks, the 28,636 development cells could be assigned directly to five folds. That would allow neighboring cells to be separated:

```text
Cell A → training
Cell B next to A → validation
```

Because neighboring cells often have similar coordinates, geology, and fossil-record patterns, the model could appear to predict well partly because the validation cells closely resemble nearby training cells.

The blocks reduce this problem:

```text
neighboring cells
→ placed in the same 25 × 25 block
→ must remain together
```

A spatial block is therefore **not a predictor** and is not used by the fitted model. It is only a grouping unit that controls which observations may be separated during validation.

## How cells, blocks, and folds relate

With the selected block width:

```text
one development cell
→ belongs to one 25 × 25 spatial block

one spatial block
→ belongs to one of five folds
```

For example:

```text
Block 2_4 → Fold 0
Block 3_6 → Fold 0
Block 5_7 → Fold 1
```

Fold 0 contains several complete blocks. The blocks may occur in different parts of the development area, but none is split between folds.

Your selected design creates 65 blocks in total, distributed so that each fold contains 12–14 blocks.

## Why a block seems to be used repeatedly

The block’s **fold assignment** never changes. Its role changes depending on which fold is currently serving as validation data.

Suppose Block `2_4` belongs to Fold 0:

| Cross-validation round | Block `2_4` |
| ---------------------- | ----------- |
| Fold 0 is validation   | Validation  |
| Fold 1 is validation   | Training    |
| Fold 2 is validation   | Training    |
| Fold 3 is validation   | Training    |
| Fold 4 is validation   | Training    |

Therefore:

* each block is used for validation exactly once;
* each block is used for training in the other four rounds;
* the cells inside a block always move together.

This is the same general logic as ordinary five-fold cross-validation, except that the indivisible units are spatial blocks rather than individual rows.

## What happens during tuning

For one candidate model configuration:

```text
Round 1:
train on folds 1–4
validate on fold 0

Round 2:
train on folds 0, 2, 3, 4
validate on fold 1

...

Round 5:
train on folds 0–3
validate on fold 4
```

The five validation scores are then summarized.

The process is repeated for every candidate model and hyperparameter configuration. The configuration with the best development-region cross-validation performance is selected according to the metric and selection rule that we will define later.

After selection:

1. the chosen pipeline is fitted again using the complete development region;
2. it is evaluated once on the untouched southern test region.

## Why distribute several blocks across every fold?

If each fold consisted of only one geographic block, the folds could differ greatly in:

* number of cells;
* positive count;
* geological conditions;
* difficulty.

Using several complete blocks per fold gives each validation round enough positive and background observations and makes model comparison more stable.

The southern held-out test region already provides the final contiguous regional test. The development folds serve a different purpose: comparing models repeatedly across several spatially grouped subsets of the development area.

## Why five folds?

Five folds were chosen as a practical compromise.

With 28,636 development cells and 650 positives, an approximately balanced five-fold design gives each validation round roughly:

```text
about 5,700 cells
about 130 positive cells
about 13 spatial blocks
```

Each training round uses approximately 80% of the development region.

Using fewer folds would provide fewer validation results and smaller training sets. For example, three folds would give only three performance estimates, with each fit using about two thirds of the development data.

Using more folds would reduce the number of blocks and positives in each validation fold and increase computation. Ten folds would contain only about six or seven blocks and approximately 65 positives per fold on average, making individual positive-rich blocks more influential.

Five folds therefore provide:

* five independent validation rounds;
* sufficiently large validation samples;
* sufficiently large training samples;
* several complete blocks per validation fold;
* manageable computation during tuning.

Five is not a universal correct number, but it is defensible for the size and spatial structure of this development dataset.

## How the block size was selected

The fold count was fixed at five. We then investigated which block width produced a sensible five-fold design.

The process was:

```text
compare block widths from 10 to 40 cells
→ remove very small and very large options
→ compare 20, 25, and 30 cells through provisional folds
→ select 25 cells
```

The 25-cell design was selected because it balanced two goals:

* meaningful spatial grouping of nearby cells;
* stable fold composition.

It produced the smallest differences in total and positive-cell counts while still providing greater spatial separation than the 20-cell design.

This was not model hyperparameter tuning. No model was fitted and no predictor-based performance result was used. The response was used only to ensure that each validation fold contained enough positives for evaluation.

One limitation should remain explicit: (2.5^\circ) is a practical grid-based separation scale, not an estimated biological or geological autocorrelation distance. The design reduces local train–validation mixing, but it cannot guarantee that all spatial dependence between neighboring blocks has disappeared.

## Useful Markdown addition for Section 6.4

```markdown
Five spatial cross-validation folds are used as a compromise between training-sample size, validation stability, and computational cost. In each round, approximately four fifths of the development region are used for training and one fifth for validation.

The spatial blocks are the indivisible units of this procedure. Every development cell belongs to exactly one block, and every block is assigned to exactly one fold. A block is used for validation when its assigned fold is held out and for training in the other four rounds. Blocks and fold identifiers are used only to define the validation splits and are not passed to the models as predictors.
```

This explanation should make the role of blocks and the reason for five folds clear before the notebook moves into preprocessing and tuning.


----------------------------------------------------

Yes, your understanding is essentially correct, with one important refinement.

## What the blocks do

We first divide the **entire development region** into (25 \times 25)-cell spatial blocks:

```text
development cells
→ neighboring cells grouped into blocks
```

Then each complete block is assigned to exactly one of the five folds:

```text
one cell → one block
one block → one fold
```

The main purpose is to stop nearby cells within the same block from being separated between training and validation.

Without blocks, two adjacent cells could be assigned independently:

```text
cell A → training
neighboring cell B → validation
```

With blocks:

```text
cell A and neighboring cell B
→ same block
→ same fold
→ always training or validation together
```

## Do the folds represent several geographic regions?

Usually yes, because each fold contains several separate blocks distributed across the development area. However, `StratifiedGroupKFold` does not explicitly optimize geographic spread. It primarily:

* keeps every block intact;
* assigns every block to one fold;
* tries to balance the response classes between folds.

The final visualization is therefore useful for confirming that the fold assignments are spatially reasonable.

## Why not make five folds that are each one contiguous region?

That would also be a valid spatial-validation design. For example:

```text
Fold 0 = northwest region
Fold 1 = northeast region
Fold 2 = central region
Fold 3 = southwest region
Fold 4 = southeast region
```

Such folds would test transfer into five large contiguous regions. However, they would likely differ strongly in:

* number of eligible cells;
* number of positive cells;
* geological composition;
* validation difficulty.

A positive-rich region could dominate one fold, while another might contain too few positives for stable evaluation.

Our design instead uses multiple complete blocks per fold. This makes the five validation samples more comparable while still preventing local blocks from being split.

The separate southern held-out test region already provides the stronger test using one contiguous unseen region. The two levels therefore complement each other:

```text
Development-region spatial CV
→ repeated, reasonably balanced model comparison

Southern held-out region
→ final contiguous regional transfer test
```

## Do blocks still matter once training begins?

Your impression is correct: **the block identifiers are not used by the model itself**.

In one cross-validation round:

```text
four folds → all their cells are used for training
one fold → all its cells are used for validation
```

Once those training and validation row indices have been created, the estimator receives only:

```text
predictor values
target labels
```

It does not receive:

```text
spatial_block_id
spatial_cv_fold
```

The blocks matter because they determined which cells were allowed to be separated before training began.

For example, if Blocks A, B, and C belong to Fold 2:

```text
Round where Fold 2 is validation:
Blocks A, B, C → validation
all other blocks → training
```

In the other four rounds, Blocks A, B, and C are part of the training data.

## The precise role of the blocks

They are best understood as **split-control metadata**:

* not predictors;
* not model inputs;
* not separate training units;
* only a way to keep nearby observations together when creating folds.

Their effect persists indirectly because they determine the composition of each training and validation set.

## One limitation

Blocks reduce local train–validation mixing, but they do not guarantee complete spatial independence. Cells on opposite sides of two neighboring block boundaries can still be geographically close even when their blocks are assigned to different folds.

A buffer between training and validation blocks could strengthen separation, but it would remove additional data and make tuning substantially more complex. The current design is defensible because it combines grouped spatial CV with a separate contiguous held-out regional test.
