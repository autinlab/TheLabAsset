# samples/empiar-12534/

One cryo-ET tomogram of a yeast mitochondrion with ribosomes on its outer membrane, and the voxel segmentation of its
membranes, binned small enough for a viewer to load whole. meso\* uses them in its `cryoet-mitochondrion` example, with
the ribosome picks and map fetched from EMPIAR and EMDB.

<img src="../../thumbs/empiar_12534_ts_005.jpg" width="340" alt="A slice of the tomogram, outer membrane in light gold, inner in dark gold">

| file | what | grid | voxel | bytes | sha256 |
|---|---|---|---|---|---|
| `YTC043_2_lam3_1_ts_005_bin3.mrc` | tomogram, mean of each 3×3×3 block, float32 (mode 2); 37 corrupt voxels of the published file set to its mean first | 227 × 320 × 111 | 29.94 Å | 32,253,184 | `94339c01f575982aff6b1f4d0180011fc5e6abf3c19885d16e9b1d0645468bbe` |
| `YTC043_2_lam3_1_ts_005_labels_bin3.mrc` | membrane labels, the commonest non-zero label of each block, int8 (mode 0) | 227 × 320 × 111 | 29.94 Å | 8,064,064 | `5b81ebd8729a884d22676b024c0dcac685caab7909289389404b20d0fe1245c0` |

Labels: **1** inner membrane, **2** outer membrane, 0 elsewhere. (Not stated in the deposition: the ribosome picks lie a
median 134 Å from label 2 and 232 Å from label 1.)

## Source and licence

[EMPIAR-12534](https://www.ebi.ac.uk/empiar/EMPIAR-12534/): Chang, Barad, Rahmani, Zid and Grotjahn (Scripps Research),
*Cytoplasmic ribosomes on mitochondria alter the local membrane environment for protein import*. Cycloheximide-treated
*S. cerevisiae* lamellae; tomogram `YTC043_2_lam3_1_ts_005` (the one with the most co-translating ribosome picks: 51).
The published tomogram is 682 × 960 × 334 at 9.98 Å (834 MB), its labels on the same grid (417 MB).

**Licence: [CC0](https://creativecommons.org/publicdomain/zero/1.0/)**, as all of EMPIAR. Please cite the paper and
EMPIAR-12534 when you use them.

Related: the ribosome picks are EMPIAR's `Particle_lists/co-translation_ribosome_CHX.star` (3.33 Å pixels), and the
co-translating ribosome map is [EMD-48751](https://www.ebi.ac.uk/emdb/EMD-48751) (contour 0.095).

## How they were made

`python tools/make_binned.py <tomogram.mrc> <labels.mrc> <out folder> 3`. The origin is the centre of the first block in
the published frame (9.98 Å on each axis), so the published picks, in Å, land in the right place without a shift. The
edge that does not fill a block is dropped (682 → 681 voxels in x, 334 → 333 in z).
