Here is an outline of the primary open datasets, spatial APIs, and cloud resources available for analyzing tree canopy and vegetation structure across California:

---

### 1. Statewide High-Resolution Canopy & Height Datasets (Sub-Meter)

* **CAL FIRE & USDA Forest Service California Urban Tree Canopy (2022 / 2018)**
  * **What it is:** High-resolution (0.6 m / 60 cm) LiDAR-assisted urban tree canopy mapping covering all 2020 Census-designated urban areas across California, along with 2018–2022 canopy change layers. Produced by EarthDefine and Dewberry under contract with the USDA Forest Service, CAL FIRE, and NOAA.
  * **Access & Formats:** Released into the public domain under CC0 1.0 Universal. Available as downloadable zipped File Geodatabases for every individual California county, or as a full 17 GB statewide geodatabase upon request.
  * **APIs & Catalog Feeds:** Hosted via CAL FIRE’s ArcGIS Hub (`urban-and-community-forestry-calfire-forestry.hub.arcgis.com`), exposing **OGC API - Records** (`/api/search/v1`), **DCAT-US 1.1 JSON**, **DCAT-AP** feeds, and RSS.

* **CTrees Sub-Meter Canopy Tree Height of California (2020)**
  * **What it is:** Wall-to-wall sub-meter canopy tree height maps of California generated using a LiDAR-informed U-Net deep learning model trained on USDA National Agriculture Imagery Program (NAIP) aerial imagery.
  * **Access & Storage Format:** Distributed through the **Registry of Open Data on AWS** under CC BY 4.0. Files are provided as **Cloud-Optimized GeoTIFFs (COGs)** in an open S3 bucket:
    * **S3 URI:** `s3://ctrees-tree-height-ca-2020/` (ARN: `arn:aws:s3:::ctrees-tree-height-ca-2020/`, Region: `us-west-2`).
    * **CLI Access:** Direct access without AWS credentials:
      ```bash
      aws s3 ls --no-sign-request s3://ctrees-tree-height-ca-2020/
      ```
     

---

### 2. Statewide Land Cover & Forest Inventory Portals (Moderate Resolution)

* **Climate Land Cover (LANDFIRE Derived) – Data.CA.gov & CNRA Geoportal**
  * **What it is:** A 30 m statewide raster covering California (representing 2016 ground conditions derived from LANDFIRE v2.0.0 Existing Vegetation Type [EVT] and Biophysical Settings [BPS]) that classifies forests, shrublands, grasslands, and developed lands.
  * **API & Integration:** Hosted by the California Natural Resources Agency (CNRA) on `data.ca.gov`.
    * **ArcGIS GeoServices REST API:** Tiled map service endpoint at `https://tiles.arcgis.com/tiles/JFYbogndXme7ddg8/arcgis/rest/services/ClimateLandCover/MapServer`.
    * **Metadata endpoints:** Direct export in JSON, CSV, and XML (DCAT).

* **USDA Forest Service Forest Inventory and Analysis (FIA) California Snapshot**
  * **What it is:** Systematic field inventory measuring forest area, species composition, carbon storage, growth, removals, and mortality from a permanent network of monitoring plots across public and private lands in California.
  * **Access:** Accessible via USDA Treesearch publications (FS-RU-1156) and the interactive **FIA One-Click State Reports** application (`doi.org/10.2737/FIA-One-Click-State-Reports`).

---

### 3. City and County Open Data APIs

* **Los Angeles County Tree Hub (LA County Public Works & Planning)**
  * **What it is:** Comprehensive urban forest data for LA County derived from high-resolution 2023 LARIAC imagery and elevation models.
  * **Layers Available:**
    * *Tree Canopy & Tree Points (2023/2024)* (raster canopy coverage and individual tree point locations).
    * *Tree Canopy Tops 2023* (detected crown top points).
    * *Tree Canopy by Census Tract* and *Percent tree canopy by census blocks*.
    * *Tree Canopy Priority Equity Index* (census-tract ranking across physical need, thermal exposure, and demographics).
  * **APIs:** Esri Feature Services, **OGC API - Records** (`trees-lacounty.hub.arcgis.com/api/search/v1`), and DCAT-US 1.1 JSON feeds.

* **City of San Francisco Urban Tree Canopy (Data.gov / Data.sf.gov)**
  * **What it is:** Urban tree canopy baseline evaluation conducted for the San Francisco Urban Forest Plan.
  * **Endpoints & Formats:** Available through the City’s Socrata-backed portal (`data.sf.gov/d/ni2e-vpbg`) and Data.gov under an Open Data Commons Public Domain Dedication (PDDL):
    * **GeoJSON API:** `https://data.sf.gov/api/v3/views/ni2e-vpbg/query.geojson?accessType=DOWNLOAD`
    * **JSON Query API:** `https://data.sf.gov/api/v3/views/ni2e-vpbg/query.json?accessType=DOWNLOAD`
    * **Direct Downloads:** CSV, KML, and KMZ.

* **Local Municipal & Regional Services (e.g., Yolo GIS / City of Davis)**
  * **Endpoints:** Feature services via ArcGIS REST endpoints (e.g., Yolo GIS Cooperative at `services8.arcgis.com/...`) providing road centerlines, functional classes, and parcels.
  * **Research-derived Datasets:** High-resolution optical canopy masks and candidate crown point shapefiles generated via GeoAI workflows (DeepForest + SAM + NAIP) deposited under open Zenodo repositories (`doi.org/10.5281/zenodo.21925526`).

---

### 4. Remote Sensing & Satellite API Collections for Custom Pipelines

If you are looking to build raw model pipelines (e.g., using PyTorch, DeepForest, or Segment Anything), key open satellite imagery APIs and collections covering California include:

* **USDA NAIP (National Agriculture Imagery Program):** 0.6 m 4-band (RGB + NIR) orthomosaics available via **Google Earth Engine** (`USDA/NAIP/DOQQ`) or AWS S3 (`s3://naip-analytic/`).
* **Dynamic World V1:** Real-time 10 m near-global land-cover and tree class probabilities derived from Sentinel-2 via Google Earth Engine (`GOOGLE/DYNAMICWORLD/V1`).
* **NASA GEDI LiDAR:** Spaceborne LiDAR waveform metrics (level-2a relative height [RH98], level-2b canopy cover, and level-4a aboveground biomass) used to ground-truth and calibrate canopy structure models across California and globally.

---

💡 *I could write a Python script using `rasterio` or `geopandas` to query the San Francisco GeoJSON API or inspect the CTrees S3 bucket if you want to explore the data structure directly.*