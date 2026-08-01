# Suitability Analysis: Optimal Cable Routing (QGIS + PyQGIS)

[English](#english) | [Deutsch](#deutsch)

![Suitability Map](Essen_Suitability_Map.png)

---

## English

### Overview

A multi-criteria suitability analysis identifying the most suitable
corridors for new underground cable/pipeline routing in Essen, Germany,
using QGIS and raster-based geoprocessing.

The analysis evaluates where new underground infrastructure could most
suitably be routed, based on three weighted criteria:

- **Terrain slope** – flatter terrain is easier and cheaper to excavate
- **Distance from roads** – used as a proxy for existing network corridors
- **Distance from buildings** – routing further from buildings reduces
  disruption and risk

Each criterion is normalized to a common 0–1 scale and combined with equal
weighting (1/3 each) into a single suitability score per pixel, producing a
continuous suitability surface across the study area.

### Methodology

1. **Data acquisition** – Copernicus GLO-30 DEM (30 m resolution) for Essen
   via OpenTopography; OpenStreetMap roads and buildings for the study area
2. **Reprojection** – DEM reprojected to EPSG:25832 (ETRS89 / UTM zone 32N)
3. **Slope calculation** – derived from the reprojected DEM
4. **Rasterization** – OSM roads and buildings vector layers converted to
   30 m raster grids matching the DEM
5. **Proximity analysis** – Euclidean distance rasters computed from the
   rasterized roads and buildings
6. **Normalization** – each criterion rescaled to 0–1:
   - Slope: inverted (lower slope → higher suitability)
   - Distance to roads / buildings: direct (farther → higher suitability)
7. **Weighted overlay** – criteria combined with equal weighting into the
   final suitability raster
8. **Cartography** – final map composed in QGIS Print Layout with a
   red-yellow-green suitability legend, north arrow, scale bar, and data
   source credit

The analysis was implemented **twice**: first step-by-step through the QGIS
GUI, then reproduced as an automated PyQGIS script (`suitability_analysis.py`)
that runs the full workflow end-to-end.

### Tools & Data

| Tool / Data | Purpose |
|---|---|
| QGIS 3.x | GIS processing and cartographic layout |
| PyQGIS / `processing` module | Workflow automation |
| Copernicus GLO-30 DEM | Elevation source (via OpenTopography) |
| OpenStreetMap | Roads and buildings vector data |
| EPSG:25832 | Coordinate reference system (ETRS89 / UTM 32N) |

### Repository Structure

```
Essen-Suitability-Analysis/
├── suitability_analysis.py    # PyQGIS automation script
├── Essen_Suitability_Map.png  # Final exported map (300 dpi)
├── LICENSE
└── README.md
```

### Results

The final suitability map highlights corridors of high suitability (green)
away from steep terrain, roads, and buildings, and low suitability (red)
close to existing infrastructure or on steeper ground. The visible
fine-grained variation in the map reflects the real micro-topography
captured by the 30 m DEM, rather than a processing artifact.

### Running the Automated Script

The workflow can be reproduced by running `suitability_analysis.py` inside
the QGIS Python Console (Plugins → Python Console → Show Editor), after
updating the file paths at the top of the script to match your local
project folder.

### Author

<Your name> – [LinkedIn](#) · [Portfolio](#)

---

## Deutsch

### Überblick

Eine multikriterielle Eignungsanalyse zur Identifikation der am besten
geeigneten Korridore für die Verlegung neuer unterirdischer Kabel- bzw.
Leitungstrassen in Essen, Deutschland, unter Verwendung von QGIS und
rasterbasierter Geoverarbeitung.

Die Analyse bewertet, wo neue unterirdische Infrastruktur am besten
verlegt werden könnte, basierend auf drei gleich gewichteten Kriterien:

- **Geländeneigung** – flacheres Gelände ist einfacher und kostengünstiger
  zu bearbeiten
- **Abstand zu Straßen** – als Näherungswert für bestehende Netzkorridore
- **Abstand zu Gebäuden** – größerer Abstand zu Gebäuden reduziert
  Störungen und Risiken

Jedes Kriterium wird auf eine einheitliche Skala von 0–1 normalisiert und
mit Gleichgewichtung (je 1/3) zu einem einzigen Eignungswert pro Pixel
kombiniert, wodurch eine kontinuierliche Eignungsoberfläche über das
gesamte Untersuchungsgebiet entsteht.

### Methodik

1. **Datenbeschaffung** – Copernicus GLO-30 DEM (30 m Auflösung) für Essen
   via OpenTopography; OpenStreetMap-Straßen und -Gebäude für das
   Untersuchungsgebiet
2. **Reprojektion** – DEM auf EPSG:25832 (ETRS89 / UTM Zone 32N) umprojiziert
3. **Neigungsberechnung** – aus dem reprojizierten DEM abgeleitet
4. **Rasterung** – OSM-Vektorlayer für Straßen und Gebäude in 30-m-Raster
   umgewandelt, passend zum DEM
5. **Näherungsanalyse** – euklidische Distanzraster aus den gerasterten
   Straßen und Gebäuden berechnet
6. **Normalisierung** – jedes Kriterium auf 0–1 skaliert:
   - Neigung: invertiert (geringere Neigung → höhere Eignung)
   - Abstand zu Straßen/Gebäuden: direkt (größerer Abstand → höhere Eignung)
7. **Gewichtete Verschneidung** – Kriterien mit Gleichgewichtung zum
   finalen Eignungsraster kombiniert
8. **Kartografie** – finale Karte im QGIS-Layout erstellt, mit
   Rot-Gelb-Grün-Legende, Nordpfeil, Maßstabsleiste und Quellenangabe

Die Analyse wurde **zweifach** umgesetzt: zunächst schrittweise über die
QGIS-Oberfläche, anschließend als automatisiertes PyQGIS-Skript
(`suitability_analysis.py`), das den gesamten Workflow durchgängig ausführt.

### Werkzeuge & Daten

| Werkzeug / Daten | Zweck |
|---|---|
| QGIS 3.x | GIS-Verarbeitung und kartografisches Layout |
| PyQGIS / `processing`-Modul | Workflow-Automatisierung |
| Copernicus GLO-30 DEM | Höhendatenquelle (via OpenTopography) |
| OpenStreetMap | Vektordaten für Straßen und Gebäude |
| EPSG:25832 | Koordinatenreferenzsystem (ETRS89 / UTM 32N) |

### Repository-Struktur

```
Essen-Suitability-Analysis/
├── suitability_analysis.py    # PyQGIS-Automatisierungsskript
├── Essen_Suitability_Map.png  # Finale exportierte Karte (300 dpi)
├── LICENSE
└── README.md
```

### Ergebnisse

Die finale Eignungskarte hebt Korridore hoher Eignung (grün) fernab von
steilem Gelände, Straßen und Gebäuden hervor, sowie Bereiche geringer
Eignung (rot) nahe bestehender Infrastruktur oder auf steilerem Gelände.
Die sichtbare feinkörnige Variation in der Karte spiegelt die reale
Mikro-Topografie des 30-m-DEM wider und ist kein Verarbeitungsfehler.

### Ausführen des automatisierten Skripts

Der Workflow lässt sich reproduzieren, indem `suitability_analysis.py`
in der QGIS-Python-Konsole (Erweiterungen → Python-Konsole → Editor
anzeigen) ausgeführt wird, nachdem die Dateipfade am Skriptanfang an den
eigenen Projektordner angepasst wurden.

### Autor

<Ihr Name> – [LinkedIn](#) · [Portfolio](#)
