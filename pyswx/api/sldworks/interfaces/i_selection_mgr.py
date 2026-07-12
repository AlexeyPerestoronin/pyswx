"""
ISelectionMgr Interface Members

Reference:
https://help.solidworks.com/2024/english/api/sldworksapi/SOLIDWORKS.Interop.sldworks~SOLIDWORKS.Interop.sldworks.ISelectionMgr.html

Status: 🔴
"""

from pyswx.api.base_interface import BaseInterface
from pyswx.api.sldworks.interfaces.i_select_data import ISelectData


class ISelectionMgr(BaseInterface):
    """
    Allows you to get information about selected objects, obtain API objects representing the selected item, and  get your selection coordinates interpreted in model or sketch space.

    Reference:
    https://help.solidworks.com/2024/english/api/sldworksapi/SolidWorks.Interop.sldworks~SolidWorks.Interop.sldworks.ISelectionMgr_members.html?
    """

    def __init__(self, com_object):
        super().__init__()
        self.com_object = com_object


    def create_select_data(self) -> ISelectData:
        """
        Creates a ISelectData object to use as argument with Select methods. 

        Reference:
        https://help.solidworks.com/2024/english/api/sldworksapi/SolidWorks.Interop.sldworks~SolidWorks.Interop.sldworks.ISelectionMgr~CreateSelectData.html
        """
        return ISelectData(self.com_object.CreateSelectData)