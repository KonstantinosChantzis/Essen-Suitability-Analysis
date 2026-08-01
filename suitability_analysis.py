import processing
from qgis.core import QgsRasterLayer, QgsProject

# --- Paths ---
PROJECT_DIR = "C:/Users/user/Desktop/QGIS_Projekte/Essen_Suitability_Analysis"
PROC_DIR = f"{PROJECT_DIR}/data_processed"
OUT_DIR = f"{PROJECT_DIR}/outputs"

dem_reprojected = f"{PROC_DIR}/essen_dem_25832.tif"   # ήδη reprojected DEM
roads_input = f"{PROC_DIR}/essen_roads.shp"
buildings_input = f"{PROC_DIR}/essen_buildings.shp"

PIXEL_SIZE = 30  # μέτρα, ίδιο με Copernicus GLO-30

print("Paths configured OK")
print("DEM:", dem_reprojected)
# --- Slope calculation ---
print("Calculating slope...")
slope_raw = f"{PROC_DIR}/essen_slope_raw.tif"
processing.run("native:slope", {
    'INPUT': dem_reprojected,
    'Z_FACTOR': 1,
    'OUTPUT': slope_raw
})
print("Slope done:", slope_raw)
# --- Get extent from DEM for consistent rasterization ---
dem_layer = QgsRasterLayer(dem_reprojected, "dem")
extent = dem_layer.extent()
extent_str = f"{extent.xMinimum()},{extent.xMaximum()},{extent.yMinimum()},{extent.yMaximum()} [EPSG:25832]"
print("Extent:", extent_str)

# --- Rasterize roads ---
print("Rasterizing roads...")
roads_raster = f"{PROC_DIR}/essen_roads_raster2.tif"
processing.run("gdal:rasterize", {
    'INPUT': roads_input,
    'FIELD': '',
    'BURN': 1,
    'UNITS': 1,
    'WIDTH': PIXEL_SIZE,
    'HEIGHT': PIXEL_SIZE,
    'EXTENT': extent_str,
    'NODATA': 0,
    'DATA_TYPE': 5,
    'INVERT': False,
    'OUTPUT': roads_raster
})
print("Roads raster done:", roads_raster)

# --- Rasterize buildings ---
print("Rasterizing buildings...")
buildings_raster = f"{PROC_DIR}/essen_buildings_raster2.tif"
processing.run("gdal:rasterize", {
    'INPUT': buildings_input,
    'FIELD': '',
    'BURN': 1,
    'UNITS': 1,
    'WIDTH': PIXEL_SIZE,
    'HEIGHT': PIXEL_SIZE,
    'EXTENT': extent_str,
    'NODATA': 0,
    'DATA_TYPE': 5,
    'INVERT': False,
    'OUTPUT': buildings_raster
})
print("Buildings raster done:", buildings_raster)
# --- Proximity: distance to roads ---
print("Computing distance to roads...")
dist_roads = f"{PROC_DIR}/essen_dist_roads2.tif"
processing.run("gdal:proximity", {
    'INPUT': roads_raster,
    'BAND': 1,
    'VALUES': '1',
    'UNITS': 0,
    'MAX_DISTANCE': 0,
    'NODATA': 0,
    'DATA_TYPE': 5,
    'OUTPUT': dist_roads
})
print("Distance to roads done:", dist_roads)

# --- Proximity: distance to buildings ---
print("Computing distance to buildings...")
dist_buildings = f"{PROC_DIR}/essen_dist_buildings2.tif"
processing.run("gdal:proximity", {
'BAND': 1,
    'INPUT': buildings_raster,'VALUES': '1',
    'UNITS': 0,
    'MAX_DISTANCE': 0,
    'NODATA': 0,
    'DATA_TYPE': 5,
    'OUTPUT': dist_buildings
})
print("Distance to buildings done:", dist_buildings)
# --- Helper function to get min/max stats ---
def get_min_max(raster_path):
    layer = QgsRasterLayer(raster_path, "tmp")
    stats = layer.dataProvider().bandStatistics(1)
    return stats.minimumValue, stats.maximumValue

# --- Normalize slope (lower slope = more suitable, so we invert) ---
print("Normalizing slope...")
slope_min, slope_max = get_min_max(slope_raw)
slope_norm = f"{PROC_DIR}/essen_suit_slope2.tif"
processing.run("gdal:rastercalculator", {
    'INPUT_A': slope_raw,
    'BAND_A': 1,
    'FORMULA': f'1 - (( A - {slope_min} ) / ( {slope_max} - {slope_min} ))',
    'RTYPE': 5,
    'OUTPUT': slope_norm
})
print("Slope normalized:", slope_norm)

# --- Normalize distance to roads (farther = more suitable) ---
print("Normalizing distance to roads...")
droads_min, droads_max = get_min_max(dist_roads)
roads_norm = f"{PROC_DIR}/essen_suit_roads2.tif"
processing.run("gdal:rastercalculator", {
    'INPUT_A': dist_roads,
    'BAND_A': 1,
    'FORMULA': f'( A - {droads_min} ) / ( {droads_max} - {droads_min} )',
    'RTYPE': 5,
    'OUTPUT': roads_norm
})
print("Roads normalized:", roads_norm)

# --- Normalize distance to buildings (farther = more suitable) ---
print("Normalizing distance to buildings...")
dbuild_min, dbuild_max = get_min_max(dist_buildings)
buildings_norm = f"{PROC_DIR}/essen_suit_buildings2.tif"
processing.run("gdal:rastercalculator", {
    'INPUT_A': dist_buildings,
    'BAND_A': 1,
    'FORMULA': f'( A - {dbuild_min} ) / ( {dbuild_max} - {dbuild_min} )',
    'RTYPE': 5,
    'OUTPUT': buildings_norm
})
print("Buildings normalized:", buildings_norm)
# --- Combine with equal weighting into final suitability raster ---
print("Combining criteria...")
final_output = f"{OUT_DIR}/essen_suitability_final_v2.tif"
processing.run("gdal:rastercalculator", {
    'INPUT_A': slope_norm,
    'BAND_A': 1,
    'INPUT_B': roads_norm,
    'BAND_B': 1,
    'INPUT_C': buildings_norm,
    'BAND_C': 1,
    'FORMULA': '( A * 0.3333 ) + ( B * 0.3333 ) + ( C * 0.3333 )',
    'RTYPE': 5,
    'OUTPUT': final_output
})
print("DONE! Final suitability raster:")
print(final_output)

# --- Load result into the current QGIS project ---
from qgis.core import QgsRasterLayer, QgsProject
result_layer = QgsRasterLayer(final_output, "essen_suitability_final_v2")
QgsProject.instance().addMapLayer(result_layer)
print("Layer added to project.")
