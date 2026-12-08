"""New numerical RUSLE example using artificial factors."""
import numpy as np

def rusle(r, k, ls, c, p):
    arrays = [np.asarray(a, dtype=float) for a in (r, k, ls, c, p)]
    if len({a.shape for a in arrays}) != 1:
        raise ValueError('All factor arrays must have identical shapes.')
    if any(np.isinf(a).any() or (a < 0).any() for a in arrays):
        raise ValueError('Factors must be nonnegative; NaN represents missing data.')
    if any((a > 1).any() for a in arrays[3:]):
        raise ValueError('This demonstration expects C and P in [0, 1].')
    return np.prod(np.stack(arrays), axis=0)

if __name__ == '__main__':
    a = rusle([100, 150, np.nan], [0.03, 0.04, 0.02], [2, 5, 1], [0.2, 0.5, 0.3], [1, 0.8, 1])
    np.testing.assert_allclose(a, [1.2, 12.0, np.nan], equal_nan=True)
    print('SYNTHETIC FACTORS ONLY — illustrative soil loss (t/ha/year):', a)
