"""
IFeature Interface Members

Allows access to the feature type, name, parameter data, and the next feature in the FeatureManager design tree.

Reference:
https://help.solidworks.com/2024/english/api/sldworksapi/SolidWorks.Interop.sldworks~SolidWorks.Interop.sldworks.IFeature_members.html

Status: 🔴
"""

from pyswx.api.base_interface import BaseInterface


class IFeature(BaseInterface):
    def __init__(self, com_object):
        super().__init__()
        self.com_object = com_object

    def __repr__(self) -> str:
        return f"IFeature(name = {self.name}, type_name = {self.type_name_2})"

    @property
    def name(self) -> str:
        """
        Gets or sets the name of the current feature.

        Reference:
        https://help.solidworks.com/2024/english/api/sldworksapi/SolidWorks.Interop.sldworks~SolidWorks.Interop.sldworks.IFeature~Name.html
        """
        return str(self.com_object.Name)

    @property
    def type_name(self) -> str:
        """
        Gets the type of feature (I).

        Reference:
        https://help.solidworks.com/2024/english/api/sldworksapi/SolidWorks.Interop.sldworks~SolidWorks.Interop.sldworks.IFeature~GetTypeName.html
        """
        return str(self.com_object.GetTypeName)

    @property
    def type_name_2(self) -> str:
        """
        Gets the type of feature (II).

        Reference:
        https://help.solidworks.com/2024/english/api/sldworksapi/SolidWorks.Interop.sldworks~SolidWorks.Interop.sldworks.IFeature~GetTypeName2.html
        """
        return str(self.com_object.GetTypeName2)

    def get_next_feature(self) -> 'IFeature':
        """
        Gets the next feature in the part.

        Reference:
        https://help.solidworks.com/2024/english/api/sldworksapi/SolidWorks.Interop.sldworks~SolidWorks.Interop.sldworks.IFeature~GetNextFeature.html
        """
        com_object = self.com_object.GetNextFeature
        return IFeature(com_object) if com_object else None

    def get_specific_feature_2(self):
        """
        Gets the more specific interface to a selected feature. 

        Reference:
        https://help.solidworks.com/2024/english/api/sldworksapi/SolidWorks.Interop.sldworks~SolidWorks.Interop.sldworks.IFeature~GetSpecificFeature2.html
        """
        return self.com_object.GetSpecificFeature2
    

