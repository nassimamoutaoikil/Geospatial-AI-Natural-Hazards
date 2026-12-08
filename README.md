# Geospatial AI for Natural Hazards and Climate Resilience

**Nassima Moutaoikil, PhD in Geosciences | Morocco**

This research portfolio brings together GIS, Earth observation, machine learning and watershed-scale natural hazard assessment, with a focus on Morocco and the Oued Beht watershed. My doctoral research investigated soil erosion, slope instability and radiological risk using spatial modelling and machine learning.

## Explore the portfolio

| Module | Focus | Status |
| --- | --- | --- |
| [Landslide susceptibility](landslides/) | Random Forest and SVM, grouped model evaluation | New runnable demonstration with synthetic data |
| [Soil erosion](soil_erosion/) | RUSLE factor integration | New numerical example |
| [Earth observation](earth_observation/) | Sentinel-2 NDVI change detection | Example script; requires a user-defined study area |
| [OpenHazard Morocco](openhazard/) | Accessible climate-risk information and community participation | Proposed project, not a deployed product |

The examples were newly prepared with AI assistance and are **not** the original doctoral code, datasets, validated maps or published results. No confidential or unpublished research data are included. Replace demonstration inputs only with authorized data. Research collaboration and community partnerships for the proposed project are not yet established by this repository.

## Selected research outputs

- Moutaoikil et al. (2024). *The impact of soil erosion on environments: A case study of the Oued Beht Watershed (Morocco).* BIO Web of Conferences 115, 01006. [DOI](https://doi.org/10.1051/bioconf/202411501006).
- Moutaoikil et al. (2025). *Assessment of Water Erosion in the Semi-Arid Oued Beht Watershed Using Satellite Data and Comparative Modeling Approaches.* EGU General Assembly. [Conference abstract](https://doi.org/10.5194/egusphere-egu25-2178).

## Quick start

From the repository root, using Python 3.10 or later:

```bash
python -m venv .venv
# Activate the environment: Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
python landslides/demo.py
python soil_erosion/demo.py
```

The Python examples print demonstration results. The Earth Engine example runs separately in the Earth Engine Code Editor and has not been tested against the service here.

## Responsible use

These examples are for education and research, not operational hazard warnings or site-specific engineering decisions. Spatial validation, independent observations, uncertainty assessment and local review are necessary before real-world use. See [data and validation notes](docs/data-and-validation.md).

## Rights and contributions

No open-source license has been selected yet. Public visibility alone does not grant permission to reuse this material. Review ownership, institutional obligations and third-party data terms before adding a license or publishing original research material.
