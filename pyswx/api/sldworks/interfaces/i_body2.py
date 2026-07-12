"""
IBody2 Interface Members

Reference:
https://help.solidworks.com/2024/english/api/sldworksapi/SolidWorks.Interop.sldworks~SolidWorks.Interop.sldworks.IBody2_members.html

Status: 🔴
"""

from typing import Tuple, List
from typing import Optional

from pyswx.api.base_interface import BaseInterface
from pyswx.api.sldworks.interfaces.i_feature import IFeature
from pyswx.api.sldworks.interfaces.i_face2 import IFace2

from .i_math_transform import IMathTransform


class IBody2(BaseInterface):
    """
    Represents unique body in SW-project

    Reference:
    https://help.solidworks.com/2024/english/api/sldworksapi/SolidWorks.Interop.sldworks~SolidWorks.Interop.sldworks.IBody2_members.html
    """

    def __init__(self, com_object):
        super().__init__()
        self.com_object = com_object

    def __repr__(self) -> str:
        return f"IBody2(name={self.name})"

    @property
    def name(self) -> str:
        """
        Gets or sets the name of the selected body. 

        Reference:
        https://help.solidworks.com/2024/english/api/sldworksapi/SolidWorks.Interop.sldworks~SolidWorks.Interop.sldworks.IBody2~Name.html
        """
        return str(self.com_object.Name)

    def select_2(self, append: bool) -> bool:
        """
        Selects this body and marks it.

        Reference:
        https://help.solidworks.com/2024/english/api/sldworksapi/SolidWorks.Interop.sldworks~SolidWorks.Interop.sldworks.IBody2~Select2.html
        """

        # NOTE: by undefined reason, this doesn't work with win32com.client.VARIANT object
        # from pythoncom import VT_BOOL
        # from win32com.client import VARIANT
        # in_append = VARIANT(VT_BOOL, append)
        return self.com_object.Select2(append, None)

    def get_coincidence_transform_2(self, reference_body: 'IBody2') -> Tuple[bool, Optional[IMathTransform]]:
        """
        Calculates the transformation matrix, which would make the input body coincident with this body if the transformation matrix is applied. 

        Reference:
        https://help.solidworks.com/2024/english/api/sldworksapi/SolidWorks.Interop.sldworks~SolidWorks.Interop.sldworks.IBody2~GetCoincidenceTransform2.html
        """
        result, math_transform_com = self.com_object.GetCoincidenceTransform2(reference_body.com_object)
        if result:
            return True, IMathTransform(math_transform_com)
        return False, None

    def get_features(self) -> List[IFeature]:
        """
        Gets the features in this body in a multibody sheet metal part.

        Reference:
        https://help.solidworks.com/2024/english/api/sldworksapi/SolidWorks.Interop.sldworks~SolidWorks.Interop.sldworks.IBody2~GetFeatures.html
        """
        features = self.com_object.GetFeatures()
        return [IFeature(feature) for feature in features]

    def get_first_face(self) -> IFace2:
        """
        Finds the first face in a body and returns the face.

        Reference:
        https://help.solidworks.com/2024/english/api/sldworksapi/SolidWorks.Interop.sldworks~SolidWorks.Interop.sldworks.IBody2~GetFirstFace.html
        """
        first_face = self.com_object.GetFirstFace()
        return IFace2(first_face)

    def get_faces(self) -> List[IFace2]:
        """
        Gets all of the faces on the body.

        Reference:
        https://help.solidworks.com/2024/english/api/sldworksapi/SolidWorks.Interop.sldworks~SolidWorks.Interop.sldworks.IBody2~GetFaces.html
        """
        faces = self.com_object.GetFaces()
        return [IFace2(face) for face in faces]