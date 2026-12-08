# Landslide susceptibility — machine learning demonstration

This module generates artificial slope, rainfall, elevation, vegetation and distance-to-river values, artificial groups and labels. Random Forest and SVM are evaluated using balanced accuracy, ROC-AUC and macro F1 with a group-wise train/test split.

Run from the repository root:

```bash
python landslides/demo.py
```

Printed scores are synthetic demonstration metrics, not Oued Beht research results. The groups are not real geographic coordinates. Real mapping requires authorized data, spatially independent validation, calibration and uncertainty assessment. Raster prediction and export are not implemented.
