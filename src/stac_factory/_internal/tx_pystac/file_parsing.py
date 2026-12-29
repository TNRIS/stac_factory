from ..util import log_info
from osgeo import gdal
from pathlib import Path


class TypeDescriptor(dict):
    """
    Docstring for TypeDescriptor
    """

    def __init__(self, description: str, media_type: str, usage: str):
        super(TypeDescriptor, self).__init__()
        self["description"] = description
        self["media_type"] = media_type
        self["usage"] = usage


file_types: dict[str, TypeDescriptor] = {
    ".aux": TypeDescriptor(
        "Auxiliary raster metadata file",
        "application/octet-stream",
        "metadata",
    ),

    ".sdw": TypeDescriptor(
        "MrSID world file for georeferencing", "text/plain", "metadata"
    ),
    ".xml": TypeDescriptor("Metadata in xml format.", "application/xml", "metadata"),
    ".txt": TypeDescriptor("Text file.", "text/plain", "metadata"),
    ".j2w": TypeDescriptor("JPEG 2000 world file", "text/plain", "metadata"),
    ".jgwx": TypeDescriptor(
        "JPEG world file (extended) for georeferencing", "text/plain", "metadata"
    ),
    ".tfw": TypeDescriptor(
        "TIFF world file for georeferencing", "text/plain", "metadata"
    ),
    ".tif.ovr": TypeDescriptor(
        "TIFF overview pyramids (reduced-resolution raster)",
        "application/octet-stream",
        "metadata",
    ),
    ".aux.xml": TypeDescriptor(
        "Auxiliary metadata in xml format", "application/xml", "metadata"
    ),
    ".jp2.aux.xml": TypeDescriptor(
        "Auxiliary metadata in xml format for .jp2 files", "application/xml", "metadata"
    ),
    ".tif.aux.xml": TypeDescriptor(
        "Auxiliary metadata in xml format for .tif files", "application/xml", "metadata"
    ),
    ".jpg.aux.xml": TypeDescriptor(
        "Auxiliary metadata in xml format for .jpg files", "application/xml", "metadata"
    ),
    ".jpg.ovr": TypeDescriptor(
        "Auxiliary overview of JPEG files", "application/octet-stream", "metadata"
    ),
    ".tif.xml": TypeDescriptor(
        "Metadata in xml format for .tif files", "application/xml", "metadata"
    ),
    ".jp2.xml": TypeDescriptor(
        "Metadata in xml format for .jp2 files", "application/xml", "metadata"
    ),
    ".sid.aux.xml": TypeDescriptor(
        "Auxiliary metadata in xml format for .sid files", "application/xml", "metadata"
    ),
    ".sid.xml": TypeDescriptor(
        "Metadata in xml format for .sid files", "application/xml", "metadata"
    ),
    ".pdf": TypeDescriptor("PDF document", "application/pdf", "metadata"),
    ".docx": TypeDescriptor(
        "Microsoft Word document (Open XML format)",
        "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
        "metadata",
    ),
    ".doc": TypeDescriptor(
        "Microsoft Word document (legacy binary format)",
        "application/msword",
        "metadata",
    ),
    ".prj": TypeDescriptor(
        "Projection definition for ESRI Shapefile", "text/plain", "metadata"
    ),
    ".cpg": TypeDescriptor(
        "Character encoding definition for ESRI Shapefile", "text/plain", "metadata"
    ),
    ".tif.vat.dbf": TypeDescriptor(
        "Raster Attribute Table (VAT) for GeoTIFF",
        "application/vnd.dbase",
        "metadata",
    ),
    ".tif.vat.cpg": TypeDescriptor(
        "Character encoding definition for GeoTIFF Raster Attribute Table (VAT)",
        "text/plain",
        "metadata",
    ),
    ".sid": TypeDescriptor("MrSID raster image", "image/x-mrsid", "data"),
    ".zip": TypeDescriptor("Zip archive", "application/zip", "data"),
    ".laz": TypeDescriptor("Compressed LiDAR point cloud", "application/vnd.laszip", "data"),
    ".img": TypeDescriptor("Raster Image file", "image/x-img", "data"),
    ".jp2": TypeDescriptor("Raster Image file", "image/jp2", "data"),
    ".tif": TypeDescriptor("GeoTIFF raster image", "image/tiff", "data"),
    ".jpg": TypeDescriptor("JPEG raster image", "image/jpeg", "data"),
    ".shp": TypeDescriptor(
        "ESRI Shapefile geometry data", "application/x-shapefile", "data"
    ),
    ".dbf": TypeDescriptor(
        "dBase attribute table for ESRI Shapefile", "application/vnd.dbase", "data"
    ),
    ".shx": TypeDescriptor(
        "ESRI Shapefile geometry index", "application/octet-stream", "data"
    ),
    ".json": TypeDescriptor("JSON data file", "application/json", "data"),
    ".geojson": TypeDescriptor(
        "GeoJSON geographic feature data", "application/geo+json", "data"
    ),
    ".gpkg": TypeDescriptor(
        "GeoPackage geospatial database", "application/geopackage+sqlite3", "data"
    ),
    ".fgb": TypeDescriptor(
        "FlatGeobuf vector data", "application/vnd.flatgeobuf", "data"
    ),
    ".kml": TypeDescriptor(
        "Keyhole Markup Language geographic data",
        "application/vnd.google-earth.kml+xml",
        "data",
    ),
    ".kmz": TypeDescriptor(
        "Compressed KML geographic data", "application/vnd.google-earth.kmz", "data"
    ),
    ".las": TypeDescriptor(
        "LAS LiDAR point cloud data", "application/vnd.las", "data"
    ),
    ".copc.laz": TypeDescriptor(
        "Cloud Optimized Point Cloud (COPC)",
        "application/vnd.laszip+copc",
        "data",
    ),
    ".csv": TypeDescriptor("Comma-separated values", "text/csv", "data"),
    ".parquet": TypeDescriptor(
        "Apache Parquet data", "application/vnd.apache.parquet", "data"
    ),
    ".geoparquet": TypeDescriptor(
        "GeoParquet geospatial data", "application/vnd.apache.parquet", "data"
    ),
    ".vrt": TypeDescriptor(
        "GDAL virtual dataset referencing raster or vector data",
        "application/xml",
        "data",
    ),    
    ".nc": TypeDescriptor(
        "NetCDF multidimensional scientific data, including geospatial datasets",
        "application/x-netcdf",
        "data",
    ),
    ".h5": TypeDescriptor(
        "HDF5 scientific data", "application/x-hdf5", "data"
    ),
    ".asc": TypeDescriptor("ESRI ASCII Grid raster", "text/plain", "data"),
    ".gdb": TypeDescriptor(
        "ESRI File Geodatabase directory containing spatial and attribute datasets",
        "application/octet-stream",
        "data",
    ),
    ".yaml": TypeDescriptor("YAML metadata file", "application/yaml", "metadata"),
    ".yml": TypeDescriptor("YAML metadata file", "application/yaml", "metadata"),
    ".html": TypeDescriptor("HTML documentation", "text/html", "metadata"),
    ".htm": TypeDescriptor("HTML documentation", "text/html", "metadata"),
    ".md": TypeDescriptor("Markdown documentation", "text/markdown", "metadata"),
    ".xlsx": TypeDescriptor(
        "Microsoft Excel spreadsheet",
        "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        "metadata",
    ),
    ".xls": TypeDescriptor(
        "Microsoft Excel spreadsheet (legacy)",
        "application/vnd.ms-excel",
        "metadata",
    ),
    ".jsonld": TypeDescriptor(
        "JSON-LD linked data metadata", "application/ld+json", "metadata"
    ),
    ".shp.xml": TypeDescriptor(
        "ESRI Shapefile XML metadata", "application/xml", "metadata"
    ),
    ".dbf.xml": TypeDescriptor(
        "dBase attribute table XML metadata", "application/xml", "metadata"
    ),
    ".iso.xml": TypeDescriptor(
        "ISO geographic metadata", "application/xml", "metadata"
    ),
    ".qmd": TypeDescriptor("QGIS metadata file", "application/xml", "metadata"),
    ".sbn": TypeDescriptor(
        "ESRI Shapefile spatial index", "application/octet-stream", "metadata"
    ),
    ".sbx": TypeDescriptor(
        "ESRI Shapefile spatial index companion",
        "application/octet-stream",
        "metadata",
    ),
    ".qix": TypeDescriptor(
        "Shapefile spatial index", "application/octet-stream", "metadata"
    ),
    ".lyr": TypeDescriptor(
        "ArcGIS layer definition", "application/octet-stream", "metadata"
    ),
    ".lyrx": TypeDescriptor(
        "ArcGIS Pro layer definition", "application/octet-stream", "metadata"
    ),
    ".qml": TypeDescriptor("QGIS layer styling", "application/xml", "metadata"),
    ".sld": TypeDescriptor(
        "Styled Layer Descriptor", "application/xml", "metadata"
    ),
    ".tfwx": TypeDescriptor(
        "Extended TIFF world file", "text/plain", "metadata"
    ),
    ".jgw": TypeDescriptor("JPEG world file", "text/plain", "metadata"),
    ".pgw": TypeDescriptor("PNG world file", "text/plain", "metadata"),
    ".wld": TypeDescriptor("Generic world file", "text/plain", "metadata"),
    ".ovr": TypeDescriptor(
        "Raster overview pyramids", "application/octet-stream", "metadata"
    ),
    ".rrd": TypeDescriptor(
        "Reduced resolution raster dataset", "application/octet-stream", "metadata"
    )
}


class RoleBuilder:
    """Builds STAC roles for resources and caches ZIP role lookups."""

    def __init__(self, s3_bucket_url: str):
        """
        Initialize the role builder.

        Args:
            s3_bucket_url: S3 bucket URL used for zip inspection.
        """
        self.s3_bucket_url = s3_bucket_url
        self.zip_role_store: dict[str, list[str]] = {}

    def build_roles_for(self, resource, is_s3 = True, uniform_zip: bool = False) -> list[str]:
        """
        Build a list of STAC roles for a resource.

        For ZIP files, attempts to determine contained file types from the
        filename or archive contents. When uniform_zip is True, roles may
        be reused for ZIP files of the same resource type.

        Args:
            resource: Resource to generate roles for.
            uniform_zip: Indicates that ZIP files of the same resource
                type are expected to contain identical contents, allowing
                cached roles to be reused.

        Returns:
            Ordered list of unique roles.

        Raises:
            ValueError: If the resource file type is unsupported.
        """

        zip_roles: list[str] = []
        if resource.ext == ".zip":
            try:
                if uniform_zip and resource.type in self.zip_role_store:
                    return self.zip_role_store[resource.type]

                # Was told maybe they'd have file type info after the underscore. So gonna check.
                postzip = resource.fname.split("_")[-1]
                maybeftype = f".{postzip.removesuffix('.zip')}"
                if maybeftype in file_types:
                    zip_roles.append(maybeftype)
                else:
                    # Try to deduce from the files inside.
                    vsi_path = f"/vsizip//vsicurl/{self.s3_bucket_url}/{resource.path}"
                    dirs = []
                    if(is_s3):
                        dirs = gdal.listdir(vsi_path) or []
                    else:
                        dirs = gdal.listdir(f"/vsizip/{resource.path}")
                    for d in dirs:
                        if hasattr(d, "name") and isinstance(d.name, str):
                            path = Path(d.name)
                            ext = "".join(path.suffixes)
                            if ext in file_types:
                                zip_roles.append(ext)
            except Exception as e:
                log_info(
                    f"Error trying to deduce the zip filetype for {resource.fname}", e
                )

        if resource.ext in file_types:
            roles = list(file_types[resource.ext].values())
            roles.append(resource.ext)
            roles.append(resource.type)
            roles.extend(zip_roles)

            unique_roles = list(dict.fromkeys(roles))
            if resource.ext == ".zip" and uniform_zip:
                self.zip_role_store[resource.type] = unique_roles
            return unique_roles
        else:
            print(f"Filetype {resource.ext} not found for stac_items in: {resource.path}")
            return list()