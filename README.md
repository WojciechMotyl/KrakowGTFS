# Krakow GTFS Data Analysis

This repository explores Krakow public transport data, including real-time vehicle-position records. The analysis is available in [`notebooks/01_raw_audit.ipynb`](notebooks/01_raw_audit.ipynb), with a Quarto website scaffold for sharing the project.

## Repository structure

- `notebooks/01_raw_audit.ipynb` — raw-data audit and visualizations
- `src/krakow_analytics/` — Python modules used to load and process the data
- `_quarto.yml`, `index.qmd`, and `about.qmd` — Quarto website configuration and pages
- `.github/workflows/publish.yml` — automated GitHub Pages deployment
- `requirements.txt` — Python packages used by the website and analysis

## Customize the analysis

Edit the notebook and the Quarto pages to update the analysis, findings, and project details. The notebook uses the outputs saved in the file when the site is built; its Python cells are not rerun by the publishing workflow. After installing Quarto, install the Python dependencies and preview the site locally:

```sh
pip install -r requirements.txt
quarto preview
```

## Publish with GitHub Pages

The workflow builds and publishes the site to the `gh-pages` branch when changes are pushed to `main`. It can also be started manually from the repository's **Actions** tab.

To make the published site available, open **Settings → Pages** and select **Deploy from a branch**, then choose the `gh-pages` branch and `/ (root)` as the folder. Save the settings; GitHub Pages will publish the site and show its URL on that page.
