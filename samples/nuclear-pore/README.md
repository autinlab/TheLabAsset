# Nuclear pore with a capsid (coarse-grained, LAMMPS)

`nuclear-pore.lammpstrj.gz`: a short coarse-grained molecular dynamics trajectory of a nuclear pore complex in
its double membrane, with a capsid entering it from above. A LAMMPS text dump, gzip-compressed.

| | |
|---|---|
| Beads | 525,304 in 94,105 molecules of 24 kinds (92,087 four-bead lipids; 1,314 copies of a 46-bead molecule form the capsid) |
| Frames | 5: steps 0, 50,000, 100,000, 150,000 and 200,000 |
| Box | 2022.5 x 2022.5 x 3000 (taken as Å), periodic in x and y |
| Columns | `id mol type xs ys zs` (scaled coordinates) |
| Size | 39 MB; 118 MB uncompressed |
| SHA-256 | `0d9ae430a347285f97f6e284111fd6fb4ca3bce02984c810f1e9b11e73b1a9be` |

**Source:** simulated by Ludovic Autin (Scripps Research), reproducing the simulations of

> A. Hudait, G. A. Voth. HIV-1 capsid shape, orientation, and entropic elasticity regulate translocation into the
> nuclear pore complex. *PNAS* 121(4), e2313737121 (2024). https://doi.org/10.1073/pnas.2313737121

Please cite the paper when you use this file. It is a reproduction, not the authors' own data.

**Licence:** not stated yet. Until it is, ask the lab before reusing this file.

The file is `small_5.lammpstrj`, compressed and renamed; its content is unchanged.

```
https://raw.githubusercontent.com/autinlab/TheLabAsset/main/samples/nuclear-pore/nuclear-pore.lammpstrj.gz
```

Used by the Illustrate web viewer (Open > Examples > Trajectories).
