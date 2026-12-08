// Educational template. Draw/import an Earth Engine geometry named aoi first.
function maskS2(image) {
  var scl = image.select('SCL');
  var valid = scl.eq(4).or(scl.eq(5)).or(scl.eq(6));
  var reflectance = image.select(['B4', 'B8']).multiply(0.0001).updateMask(valid);
  return reflectance.normalizedDifference(['B8', 'B4']).rename('NDVI')
    .copyProperties(image, ['system:time_start']);
}
function period(start, end) {
  var collection = ee.ImageCollection('COPERNICUS/S2_SR_HARMONIZED')
    .filterBounds(aoi).filterDate(start, end)
    .filter(ee.Filter.lt('CLOUDY_PIXEL_PERCENTAGE', 80)).map(maskS2);
  print(start + ' to ' + end + ' images', collection.size());
  return collection.median().clip(aoi);
}
// End dates are exclusive.
var before = period('2024-01-01', '2024-04-01');
var after = period('2024-04-01', '2024-07-01');
var change = after.subtract(before).rename('dNDVI');
Map.centerObject(aoi);
Map.addLayer(before, {min: -0.2, max: 0.8, palette: ['brown', 'white', 'green']}, 'Before NDVI');
Map.addLayer(after, {min: -0.2, max: 0.8, palette: ['brown', 'white', 'green']}, 'After NDVI');
Map.addLayer(change, {min: -0.5, max: 0.5, palette: ['red', 'white', 'blue']}, 'NDVI change');
