"""
IMathTransform Interface Members

Reference:
https://help.solidworks.com/2024/english/api/sldworksapi/SOLIDWORKS.Interop.sldworks~SOLIDWORKS.Interop.sldworks.IMathTransform.html

Status: 🔴
"""

from typing import Tuple

from pyswx.api.base_interface import BaseInterface

class IMathTransform(BaseInterface):
    """
    Provides a simplified interface for manipulating transformation matrix data.

    Reference:
    https://help.solidworks.com/2024/english/api/sldworksapi/SOLIDWORKS.Interop.sldworks~SOLIDWORKS.Interop.sldworks.IMathTransform.html
    """

    def __init__(self, com_object):
        super().__init__()
        self.com_object = com_object

    def __repr__(self) -> str:
        return f"IMathTransform(com_object={self.com_object})"

    @property
    def array_data(self) -> Tuple[float, ...]:
        """
        Gets and sets the array of 16 doubles for this transform. 
        
        Reference:
        https://help.solidworks.com/2024/english/api/sldworksapi/SolidWorks.Interop.sldworks~SolidWorks.Interop.sldworks.IMathTransform~ArrayData.html
        """
        return self.com_object.ArrayData
