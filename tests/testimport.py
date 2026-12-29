from stac_factory import S3Config, gen_this_stac_collection
from stac_factory import tx_types
from stac_factory._internal import TypeExtent

DATA_WH_CONF = None
DATA_WH_CONF_HISTORIC = None

# This ContentInput Typed Dict is meant to test a specific id
# example: stratmap-2019-50cm-brown-county
content_input = tx_types.ContentInput(
    **{
        "id": "stratmap-2026-address-points"
    }
)

whconf = S3Config(
    BUCKET_URL="http://test-gio-data-warehouse.s3-website-us-east-1.amazonaws.com/",
    BUCKET="test-gio-data-warehouse",
    ROOT="data/cataloged/general/collections/",
)

gen_this_stac_collection(content_input, whconf)
