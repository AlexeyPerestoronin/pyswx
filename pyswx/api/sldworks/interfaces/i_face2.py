"""
IFace2 Interface Members

Reference:
https://help.solidworks.com/2024/english/api/sldworksapi/SolidWorks.Interop.sldworks~SolidWorks.Interop.sldworks.IFace2.html

Status: 🔴
"""

from pyswx.api.base_interface import BaseInterface
from pyswx.api.sldworks.interfaces.i_surface import ISurface
from pyswx.api.sldworks.interfaces.i_select_data import ISelectData

class IFace2(BaseInterface):
    """
    Allows access to the underlying edge, loop, and surface to the owning body or feature, and to face tessellation, trim data.

    Reference:
    https://help.solidworks.com/2024/english/api/sldworksapi/SolidWorks.Interop.sldworks~SolidWorks.Interop.sldworks.IFace2.html
    """

    def __init__(self, com_object):
        super().__init__()
        self.com_object = com_object

    def get_surface(self) -> ISurface:
        """
        Gets the surface referenced by this face.

        Reference:
        https://help.solidworks.com/2024/english/api/sldworksapi/SolidWorks.Interop.sldworks~SolidWorks.Interop.sldworks.IFace2~GetSurface.html
        """
        surface = self.com_object.GetSurface
        return ISurface(surface)

    def get_area(self) -> int:
        """
        Gets the surface referenced by this face.

        Reference:
        https://help.solidworks.com/2024/english/api/sldworksapi/SolidWorks.Interop.sldworks~SolidWorks.Interop.sldworks.IFace2~GetArea.html
        """
        return self.com_object.GetArea

    def get_next_face(self) -> 'IFace2':
        """
        Gets the next face in a body. 

        Reference:
        https://help.solidworks.com/2024/english/api/sldworksapi/SolidWorks.Interop.sldworks~SolidWorks.Interop.sldworks.IFace2~GetNextFace.html
        """
        next_face = self.com_object.GetNextFace()
        return IFace2(next_face)

    def select_4(self, append: bool, selected_data: ISelectData) -> bool:
        """
        Selects an entity and marks it.

        Reference:
        https://help.solidworks.com/2024/english/api/sldworksapi/SolidWorks.Interop.sldworks~SolidWorks.Interop.sldworks.IEntity~Select4.html
        """
        return self.com_object.Select4(append, selected_data.com_object)
