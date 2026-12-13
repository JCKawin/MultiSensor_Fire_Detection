# D2.9 leakage report

Date: 2026-12-14. `imagehash` 5.0.3, `imagehash.phash`, `hash_size=8` (64-bit). Pillow 13.0.0. Near-duplicate means Hamming distance ≤ 6.

This is not the full clean test set. D-Fire pixels are absent (D2.1, OneDrive login). FASDD pixels are absent (D2.2, 82 GB archive not downloaded). Pyronear train shards are absent, so a Pyronear image cannot be checked against a Pyronear train hash. The one FIgLib sequence has no boxes and no split, so it is not a test id.

## Images hashed

| Dataset | Split | Hashed |
|---|---|---|
| fcdnet | test | 96 |
| fcdnet | train | 2676 |
| fcdnet | valid | 306 |
| figlib | unlabeled | 81 |
| pyro_sdis | val | 1129 |

Missing files: 0.

## Near-duplicate pairs (Hamming ≤ 6)

| Side A | Side B | Pairs |
|---|---|---|
| fcdnet train | fcdnet train | 6507 |
| fcdnet train | fcdnet valid | 2433 |
| pyro_sdis val | pyro_sdis val | 2003 |
| figlib unlabeled | figlib unlabeled | 1323 |
| fcdnet test | fcdnet train | 545 |
| fcdnet valid | fcdnet valid | 343 |
| fcdnet test | fcdnet valid | 126 |
| fcdnet test | fcdnet test | 27 |

Pair total: 13307.

## Held-out images that match another dataset

FCDNet official test images with a hash within 6 of any other dataset: 0.00% (0/96).
FCDNet official test images with a hash within 6 of another dataset's TRAIN split: 0.00% (0/96). The only other TRAIN pixels on disk would have to come from Pyronear or FIgLib. Pyronear train is absent. FIgLib is unlabeled, not train.
Pyronear official val images with a hash within 6 of any other dataset: 0.00% (0/1129).
Pyronear official val images with a hash within 6 of another dataset's TRAIN split: 0.00% (0/1129). The other TRAIN split on disk is FCDNet train.

FCDNet official test images within 6 of an FCDNet TRAIN image: 67.71% (65/96). Those stay in the official test list. The D2.7 decision kept that split. The dataset README says augmentation made 3 versions of each source image, so near-duplicates inside FCDNet are expected.

## clean_test_ids.json

`datasets/processed/clean_test_ids.json` is gitignored with the rest of `datasets/processed/`. Its `status` is `INCOMPLETE`. It keeps FCDNet test ids and Pyronear val ids that did not match another dataset. It does not contain D-Fire, FASDD, or FIgLib. Final experiments must not treat this file as the finished clean test set.

Kept FCDNet test ids: 96 of 96. Kept Pyronear val ids: 1129 of 1129. Removed for a cross-dataset hit: 0.

## Example pairs

- fcdnet:1 vs fcdnet:725, Hamming 6
- fcdnet:1 vs fcdnet:733, Hamming 6
- fcdnet:1 vs fcdnet:746, Hamming 6
- fcdnet:1 vs fcdnet:943, Hamming 6
- fcdnet:1 vs fcdnet:946, Hamming 4
- fcdnet:1 vs fcdnet:1386, Hamming 6
- fcdnet:1 vs fcdnet:2720, Hamming 6
- fcdnet:1 vs fcdnet:2721, Hamming 6
- fcdnet:4 vs fcdnet:2542, Hamming 4
- fcdnet:7 vs fcdnet:977, Hamming 6
- fcdnet:7 vs fcdnet:1317, Hamming 6
- fcdnet:7 vs fcdnet:1564, Hamming 4
- fcdnet:7 vs fcdnet:1935, Hamming 6
- fcdnet:7 vs fcdnet:2655, Hamming 6
- fcdnet:7 vs fcdnet:2669, Hamming 6
