# samples/christmas-tree/

A Christmas tree made of proteins and DNA, about 7.5 million atoms, and a simulated cryo-ET tomogram of it. It is art, not
a biological model: the molecules are real, their arrangement is not, and **the tomogram is simulated, not measured**.

<img src="../../thumbs/christmas_tree.jpg" width="680" alt="The molecular tree, and a slice through its simulated tomogram">

| file | what | grid | voxel | bytes | sha256 |
|---|---|---|---|---|---|
| `christmas-tree.bcif` | the tree: 7,469,658 atoms in 4,868 placements, as one mmCIF assembly | Å | | 4,902,405 | `16743b9b071e2308e08f41e540d191e4dce2a44eab177355ba44aca41a983f7d` |
| `christmas-tree-tomogram.mrc` | simulated tomogram, protein dark (negative), int8 (mode 0) | 256 × 256 × 224 | 8 Å | 14,681,088 | `611d3e8d4a16373e161dd9cb0440587d2b554cceb5a0e6a3ed430319bf33acc3` |

Both share one frame, in Å, y up: the MRC header's origin places the volume on the atoms without a shift. For an
isosurface, flip the contrast first (ChimeraX: `volume scale #1 factor -1`).

## The molecules

| part | molecule | PDB |
|---|---|---|
| star | wheat Sr35 resistosome | 7XE0 |
| garland | B-DNA whose codons read MERRYCHRISTMASHAPPYNEWYEAR* | base pairs of 1BNA |
| on the garland | Zif268, GCN4, lambda repressor, Antennapedia, MyoD, p53 | 1AAY, 1YSA, 1LMB, 9ANT, 1MDY, 1TUP |
| balls | ferritin, Dps, hemoglobin | 1FHA, 1DPS, 2HHB |
| baubles, rings | nucleosome, PCNA clamp | 1KX5, 1AXC |
| angels | human IgG1 antibody b12 | 1HZH |
| icicles, lanterns, bells | 1918 hemagglutinin, 20S proteasome, GroES | 1RUZ, 1RYP, 1AON |
| fairy lights | Venus, ECFP, mCherry | 1MYW, 2WSN, 2H5Q |
| needles, twigs, trunk | GCN4 leucine zipper, collagen, microtubule | 2ZTA, 1CAG, 6DPU |
| gifts | pyruvate dehydrogenase E2 cube, closed DNA circles | 1EAB |
| snow, ground | antifreeze protein, PduA shell sheet | 1HG7, 3NGK |

Some needles and garland proteins touch.

## How the tomogram was made

A multislice simulation of the atoms in ice: 41 tilts from −60° to +60°, 300 kV, 4 µm defocus, 3 e⁻/Å² a tilt (123 in
all), with electron noise, inelastic losses and gold beads. Every element has carbon's atom shape, with its own strength,
and one hydrogen is counted for each heavy atom. The beads were erased from the tilts, then the phases flipped and the tilts
back-projected. The missing wedge is real: flat things facing the beam fade. Values are the reconstruction's standard deviations × 21.17,
clipped at ±127.

## Source and licence

Coordinates from the [Protein Data Bank](https://www.rcsb.org) (CC0); please cite the entries you use. The arrangement
and the simulation are by the Autin lab, Scripps Research. **Their licence is not stated yet.**
