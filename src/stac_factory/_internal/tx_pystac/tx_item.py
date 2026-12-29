import pystac, shapely, json, remotezip, os
from datetime import datetime
from osgeo import gdal
from shapely.geometry import mapping
from typing import List, assert_type
import geopandas as gpd

from stac_factory.root import TEST_GEOJSON_ROOT
from .tx_asset import TxAsset
from .file_parsing import RoleBuilder
from ..tx_aws.s_three import WarehouseClient, Resource
from ..util import log_info, log_exception
from .. import S3Config
from ..tx_aws.aws_types import ItemPath


class ItemException(Exception):
    pass


class TxItem(pystac.Item):
    """
    STAC Item implementation for TxGIO resources.

    Builds a STAC item from one or more resources, deriving geometry,
    assets, and metadata required for catalog publication.
    """

    def __init__(
        self,
        resources: List[ItemPath],
        spatial_reference: str | list[str] | None,
        collection_name: str,
        preprocessed_geometry: dict | None,
        resolution: str | None,
        data_wh_configuration: S3Config,
        builder: RoleBuilder,
    ):
        """
        Initialize a TxItem from collection resources.

        Args:
            resources: Resources associated with the STAC item.
            spatial_reference: Spatial reference identifier. If a list is
                provided, the first value is used. Defaults to EPSG:4326
                when not supplied.
            collection_name: Collection containing the item.
            preprocessed_geometry: Optional precomputed geometry data used
                to derive item geometry and bounds.
            resolution: Resolution metadata associated with the item.
            data_wh_configuration: Data warehouse configuration used to
                access supporting metadata.
            builder: Role builder used to determine STAC asset roles.
        """
        if isinstance(spatial_reference, list) and len(spatial_reference):
            spatial_reference = spatial_reference[0]
        elif not spatial_reference:
            spatial_reference = "EPSG:4326"
        self.spatial_reference = spatial_reference
        self.data_wh_configuration = data_wh_configuration
        self.wh_client: WarehouseClient = WarehouseClient(data_wh_configuration)
        self.stac_id = f"{collection_name}_{resources[0].index}"
        self.kwargs = gdal.InfoOptions(allMetadata=True, format="json", stats=True)
        assets: dict[str, pystac.Asset] = {}
        # resource.type, f"/{resource.path}", resource.filename

        geometries = None

        tile_id = None
        try:
            tile_id = resources[0].index
            if tile_id == '48':
                tile_id = '48000'
            
        except Exception as e:
            log_info(f"Cannot find tile_id for resource {collection_name}")
        
        if preprocessed_geometry and tile_id and len(tile_id):
            tile_name_map = {}

            # Workaround Tile ID names. Going forward this will be more consistently named. But the initial migration will have many different names here.
            if "TileID" in preprocessed_geometry:
                tile_name_map = preprocessed_geometry["TileID"].items()
            elif "CNTY_FIPS" in preprocessed_geometry:
                tile_name_map = preprocessed_geometry["CNTY_FIPS"].items()
            elif "STATE_FIPS" in preprocessed_geometry:
                tile_name_map = preprocessed_geometry["STATE_FIPS"].items()
            elif "FlightDate" in preprocessed_geometry:
                tile_name_map = preprocessed_geometry["FlightDate"].items()

            if tile_name_map == {}:
                log_info("Can't find a tile id")
            index = None
            for key, val in tile_name_map:
                if str(val) == tile_id:
                    index = key

            if index == None:  # 0 is a valid index so check for None specifically.
                raise Exception(
                    f"No index for TxItem with tile_id: {tile_id} in {self.stac_id}"
                )
            geometries = []
            s_geom = preprocessed_geometry["geometry"][index]
            simplify = s_geom.simplify(
                tolerance=0.0001, preserve_topology=True
            )  # Defaults to Douglas Peucker, recommended in api for the_geom.
            geometries.append(simplify)

            # Change this to True if you want to have geojson to test with.
            TEST_EXPORT_ITEM = False
            if TEST_EXPORT_ITEM:
                try:
                    path = f"{TEST_GEOJSON_ROOT}/{self.stac_id.split('_')[0]}/items"
                    if not os.path.exists(path):
                        os.makedirs(path)
                    with open(f"{path}/{self.stac_id}_testgeom.geojson", "w") as f:
                        f.write(shapely.to_geojson(simplify))
                except:
                    log_info("Can't write a test file skipping.")
            geometries.append(preprocessed_geometry["geometry"][index].bounds)
        else:
            geometries = [None, None]

        for resource in resources:
            if resource.index == tile_id:
                roles = builder.build_roles_for(resource, uniform_zip=True)

                asset = TxAsset(
                    resource,
                    collection_name,
                    resolution,
                    roles=roles,
                    extra_fields={
                        "file:size": resource.size,
                        "file:local_path": resource.path,
                    },
                )

                assets[f"{collection_name}-{resource.ext.split(".")[-1]}"] = asset
            # extra_fields={
            #         "file:checksum":resource.etag.split("\"")[1],
            #         "file:size":resource.size,
            #         "file:local_path":resource.path
            #     }
            # assets[resource.fname]["file:checksum"]=resource.etag.split("\"")[1]
            # assets[resource.fname]["file:size"]=resource.size,
            # assets[resource.fname]["file:local_path"]=resource.path

        geometry = geometries[0]
        bbox = geometries[1]

        super(TxItem, self).__init__(
            id=self.stac_id,
            geometry = mapping(geometries[0]) if geometries[0] is not None else None,
            bbox = list(geometries[1]) if geometries[1] is not None else None,
            datetime=datetime.utcnow(),
            properties={},  
            stac_extensions=[
                "https://stac-extensions.github.io/file/v2.1.0/schema.json"
            ],
            href=f"catalog/{collection_name}/{self.stac_id}.json",
            assets=assets
        )

        return