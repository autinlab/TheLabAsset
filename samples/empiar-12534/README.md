# samples/empiar-12534/

One cryo-ET tomogram of a yeast mitochondrion with ribosomes on its outer membrane, and the voxel segmentation of its
membranes, binned small enough for a viewer to load whole. meso\* uses them in its `cryoet-mitochondrion` example, with
the ribosome picks and map fetched from EMPIAR and EMDB.

<img src="../../thumbs/empiar_12534_ts_005.jpg" width="340" alt="A slice of the tomogram, outer membrane in light gold, inner in dark gold">

| file | what | grid | voxel | bytes | sha256 |
|---|---|---|---|---|---|
| `YTC043_2_lam3_1_ts_005_bin3.mrc` | tomogram, mean of each 3×3×3 block, float32 (mode 2) | 227 × 320 × 111 | 29.94 Å | 32,253,184 | `0309a784ff1f09dac92dde019bc8a3d4e71831c9ea17d2c7363f9ef998aafd46` |
| `YTC043_2_lam3_1_ts_005_IMM_bin3.AVV_rh90.vtp` | inner membrane surface, measured: 24,335 triangles, 28 values a triangle | Å | | 6,249,026 | `0b320e67643e2d55e264a56557fda4812b86b07b54e9f18d7eec1aac3b66198b` |
| `YTC043_2_lam3_1_ts_005_OMM_bin3.AVV_rh90.vtp` | outer membrane surface, measured: 21,320 triangles, 28 values a triangle | Å | | 5,385,770 | `365b0f2aec3539f863e892aa738fdd8cc314f7ad44fe3941fc38aecebd62ac79` |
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

## The measured surfaces

The two `.vtp` files are the membranes as surfaces, measured by the
[surface morphometrics pipeline](https://github.com/baradlab/surface_morphometrics) (Barad, Medina et al., *J Cell
Biol* 2023), run on the binned labels above with `tools/morphometrics_empiar_12534_ts005.yml`: screened Poisson meshes
(triangles of about 900 Å², trimmed 45 Å from the labels: the defaults scaled to the binned voxel), curvature at a radius of 90 Å, then the distances between and within the membranes. Each
triangle carries its values as VTK cell data, among them `curvedness_VV`, `mean_curvature_VV`, `shape_index_VV`, the
distance to the other membrane (`IMM_dist` on the outer, `OMM_dist` on the inner, in Å) and to the nearest other part
of its own (`self_dist_min`). The outer membrane is a median 121 Å from the inner (1st–99th percentile 84–388 Å).

Coordinates are in Å in the tomogram's frame, the binned grid's origin included (a vertex at voxel index × 29.94 Å +
9.98 Å), so they overlay the binned files and the published picks without a shift. Measured on the binned labels, they
are coarser than the authors' own analysis at 9.98 Å: for viewing, not for statistics.

