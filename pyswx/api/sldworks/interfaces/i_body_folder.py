"""
IBodyFolder Interface Members

Allows access to the bodies in solid, surface, and various weldment folders. 

Reference:
https://help.solidworks.com/2024/english/api/sldworksapi/SolidWorks.Interop.sldworks~SolidWorks.Interop.sldworks.IBodyFolder_members.html

Status: 🔴
"""

from typing import List

from pyswx.api.base_interface import BaseInterface
from pyswx.api.sldworks.interfaces.i_body2 import IBody2
from pyswx.api.sldworks.interfaces.i_feature import IFeature
from pyswx.api.swconst.enumerations.sw_body_folder_feature_type_e import SWBodyFolderFeatureTypE



class IBodyFolder(BaseInterface):
    def __init__(self, com_object):
        super().__init__()
        self.com_object = com_object

    def __repr__(self) -> str:
        return f"IFeature(type = {self.type})"

    @property
    def type(self) -> SWBodyFolderFeatureTypE:
        """
        Gets the type of body folder. 

        Reference:
        https://help.solidworks.com/2024/english/api/sldworksapi/SolidWorks.Interop.sldworks~SolidWorks.Interop.sldworks.IBodyFolder~Type.html
        """
        return SWBodyFolderFeatureTypE(self.com_object.Type)

    @property
    def name(self) -> str:
        """
        Gets name of the folder.
        """
        return self.get_feature().name

    def get_body_count(self) -> int:
        """
        Gets the number of bodies in the folder.

        Reference:
        https://help.solidworks.com/2024/english/api/sldworksapi/SolidWorks.Interop.sldworks~SolidWorks.Interop.sldworks.IBodyFolder~GetBodyCount.html
        """
        return int(self.com_object.GetBodyCount)

    def get_bodies(self) -> List[IBody2]:
        """
        Gets the bodies in the folder.

        Reference:
        https://help.solidworks.com/2024/english/api/sldworksapi/SolidWorks.Interop.sldworks~SolidWorks.Interop.sldworks.IBodyFolder~GetBodies.html
        """
        com_objects_bodies = self.com_object.GetBodies
        return [IBody2(com_object) for com_object in com_objects_bodies] if com_objects_bodies else []

    def get_feature(self) -> IFeature:
        """
        Gets the feature for this body folder.

        Reference:
        https://help.solidworks.com/2024/english/api/sldworksapi/SolidWorks.Interop.sldworks~SolidWorks.Interop.sldworks.IBodyFolder~GetFeature.html
        """
        return IFeature(self.com_object.GetFeature)
