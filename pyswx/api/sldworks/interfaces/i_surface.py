"""
ISurface Interface Members

Reference:
https://help.solidworks.com/2024/english/api/sldworksapi/SolidWorks.Interop.sldworks~SolidWorks.Interop.sldworks.ISurface_members.html

Status: 🔴
"""

from pyswx.api.base_interface import BaseInterface


class ISurface(BaseInterface):
    """
    Used as the underlying definition of a face.

    Reference:
    https://help.solidworks.com/2024/english/api/sldworksapi/SolidWorks.Interop.sldworks~SolidWorks.Interop.sldworks.ISurface.html
    """

    def __init__(self, com_object):
        super().__init__()
        self.com_object = com_object

    def is_plane(self) -> bool:
        """
        Gets whether the surface is a planar surface.

        Reference:
        https://help.solidworks.com/2024/english/api/sldworksapi/SolidWorks.Interop.sldworks~SolidWorks.Interop.sldworks.ISurface~IsPlane.html
        """
        return self.com_object.IsPlane
