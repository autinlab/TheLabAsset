#!/usr/bin/env python3
"""
A tomogram of EMPIAR-12534 and its membrane labels, binned for viewing.

EMPIAR-12534 (Chang, Barad, Rahmani, Zid, Grotjahn; Scripps Research) publishes its tomograms at 9.98 A a voxel
(682 x 960 x 334, 834 MB) and their voxel segmentations of the mitochondrial membranes at the same grid (417 MB).
A viewer reads a map whole, so this script bins both by a factor (3 by default: 29.94 A a voxel, 32 MB and 8 MB):

- the tomogram by the mean of each block, float32 (mode 2), after setting the voxels outside the range its header
  states (dmin to dmax) to the mean of the others: ts_005 has 37 such voxels, 35 of them in one row (z 292, y 685), up to 4e30,
  which would make the binned map's statistics meaningless;
- the labels by the most frequent label other than 0 in each block, else 0, int8 (mode 0), so a membrane a voxel or
  two thick stays continuous;
- the cell is the binned grid's, and the origin is the block's centre in the published frame (the published voxel j at
  j * 9.98 A, the binned voxel i at (f * i + (f - 1) / 2) * 9.98 A), so picks in the published frame stay where they are.

The edge that does not fill a block is dropped. The header's statistics are the binned data's.

Usage: make_binned.py <tomogram.mrc> <labels.mrc> <out folder> [factor]
"""

import os
import struct
import sys

import numpy as np


def read_mrc(path):
    with open(path, 'rb') as f:
        head = f.read(1024)
        nx, ny, nz, mode = struct.unpack('<4i', head[:16])
        ext = struct.unpack('<i', head[92:96])[0]
        cell = struct.unpack('<3f', head[40:52])
        lo, hi = struct.unpack('<2f', head[76:84])
        f.seek(1024 + ext)
        dtype = {0: np.int8, 1: np.int16, 2: np.float32, 6: np.uint16}[mode]
        data = np.fromfile(f, dtype=dtype, count=nx * ny * nz).reshape(nz, ny, nx)
    return data, (cell[0] / nx, cell[1] / ny, cell[2] / nz), (lo, hi)


def in_range(data, lo, hi):
    ok = np.isfinite(data) & (data >= lo) & (data <= hi)
    if ok.all():
        return data
    print('set', int((~ok).sum()), 'voxels outside', (lo, hi), 'to the mean')
    return np.where(ok, data, data[ok].astype(np.float64).mean()).astype(data.dtype)


def write_mrc(path, data, spacing, origin, mode):
    nz, ny, nx = data.shape
    head = bytearray(1024)
    struct.pack_into('<10i', head, 0, nx, ny, nz, mode, 0, 0, 0, nx, ny, nz)
    struct.pack_into('<6f', head, 40, nx * spacing[0], ny * spacing[1], nz * spacing[2], 90.0, 90.0, 90.0)
    struct.pack_into('<3i', head, 64, 1, 2, 3)
    d = data.astype(np.float64)
    struct.pack_into('<3f', head, 76, d.min(), d.max(), d.mean())
    struct.pack_into('<3f', head, 196, *origin)
    head[208:212] = b'MAP '
    head[212:216] = bytes([0x44, 0x44, 0, 0])
    struct.pack_into('<f', head, 216, d.std())
    struct.pack_into('<i', head, 220, 1)
    text = b'binned from EMPIAR-12534 by make_binned.py'
    head[224:224 + len(text)] = text
    with open(path, 'wb') as f:
        f.write(head)
        f.write(np.ascontiguousarray(data).tobytes())


def blocks(data, f):
    nz, ny, nx = (s // f for s in data.shape)
    return data[: nz * f, : ny * f, : nx * f].reshape(nz, f, ny, f, nx, f)


def bin_mean(data, f):
    return blocks(data, f).astype(np.float64).mean(axis=(1, 3, 5)).astype(np.float32)


def bin_labels(data, f):
    b = blocks(data, f)
    labels = [int(v) for v in np.unique(data) if v != 0]
    counts = np.stack([(b == v).sum(axis=(1, 3, 5)) for v in labels])
    best = np.asarray(labels, dtype=np.int8)[counts.argmax(axis=0)]
    return np.where(counts.max(axis=0) > 0, best, 0).astype(np.int8)


def main():
    tomo_path, labels_path, out = sys.argv[1:4]
    f = int(sys.argv[4]) if len(sys.argv) > 4 else 3
    os.makedirs(out, exist_ok=True)
    tomo, spacing, (lo, hi) = read_mrc(tomo_path)
    tomo = in_range(tomo, lo, hi)
    labels, label_spacing, _ = read_mrc(labels_path)
    assert tomo.shape == labels.shape and np.allclose(spacing, label_spacing), 'the labels are not on the grid'
    binned = tuple(s * f for s in spacing)
    origin = tuple((f - 1) / 2 * s for s in spacing)
    name = lambda p, suffix: os.path.join(out, os.path.basename(p).split('.mrc')[0] + suffix)
    t = bin_mean(tomo, f)
    write_mrc(name(tomo_path, f'_bin{f}.mrc'), t, binned, origin, 2)
    lab = bin_labels(labels, f)
    write_mrc(name(labels_path, f'_bin{f}.mrc'), lab, binned, origin, 0)
    print('tomogram', t.shape, 'labels', lab.shape, 'at', binned, 'origin', origin, 'labels', np.unique(lab))


if __name__ == '__main__':
    main()
