# Soil erosion — RUSLE factor integration

The Revised Universal Soil Loss Equation estimates long-term average sheet and rill erosion as A = R × K × LS × C × P. This example integrates compatible precomputed factor arrays; it does not derive factors from raw data or estimate gully erosion or sediment delivery.

```bash
python soil_erosion/demo.py
```

Inputs are artificial, not measured Oued Beht values. Real applications must harmonize units, raster alignment, nodata, projection and calibration. Standard compatible SI factors yield tonnes per hectare per year.
