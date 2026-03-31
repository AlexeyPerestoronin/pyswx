"""
swBodyFolderFeatureType_e Enumeration 

Reference:
https://help.solidworks.com/2024/english/api/swconst/SOLIDWORKS.Interop.swconst~SOLIDWORKS.Interop.swconst.swBodyFolderFeatureType_e.html

Status: 🟢
"""

from enum import IntEnum


class SWBodyFolderFeatureTypE(IntEnum):
    """Body folder feature types. """

    SW_BODY_SUB_FOLDER = 3 
    SW_SOLID_BODY_FOLDER = 1
    SW_SURFACE_BODY_FOLDER = 2
    SW_WELDMENT_CUT_LIST_FOLDER = 5 
    SW_WELDMENT_SUB_FOLDER = 4
