"""
swExportToDWG_e Enumeration 

Reference:
https://help.solidworks.com/2024/english/api/swconst/SOLIDWORKS.Interop.swconst~SOLIDWORKS.Interop.swconst.swExportToDWG_e.html

Status: 🟢
"""

from enum import IntEnum


class SWExportToDWG(IntEnum):
    """Options for the Action parameter of IPartDoc::ExportToDWG2"""
    
    SW_EXPORT_TO_DWG_EXPORT_ANNOTATION_VIEWS = 3
    SW_EXPORT_TO_DWG_EXPORT_SELECTED_FACES_OR_LOOPS = 2
    SW_EXPORT_TO_DWG_EXPORT_SHEET_METAL = 1
