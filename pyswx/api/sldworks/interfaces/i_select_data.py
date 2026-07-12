"""
ISelectData Interface Members

Reference:
https://help.solidworks.com/2024/english/api/sldworksapi/SOLIDWORKS.Interop.sldworks~SOLIDWORKS.Interop.sldworks.ISelectData.html

Status: 🔴
"""

from pyswx.api.base_interface import BaseInterface


class ISelectData(BaseInterface):
    """
    Allows you to select objects.

    Reference:
    https://help.solidworks.com/2024/english/api/sldworksapi/SolidWorks.Interop.sldworks~SolidWorks.Interop.sldworks.ISelectData_members.html?
    """

    def __init__(self, com_object):
        super().__init__()
        self.com_object = com_object
