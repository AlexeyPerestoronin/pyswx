"""
IAssemblyDoc Interface Members

Reference:
https://help.solidworks.com/2024/english/api/sldworksapi/SolidWorks.Interop.sldworks~SolidWorks.Interop.sldworks.IAssemblyDoc_members.html

Status: 🔴
"""
from pathlib import Path
from typing import List

from pythoncom import VT_BOOL
from win32com.client import VARIANT

from pyswx.api.base_interface import BaseInterface
from pyswx.api.sldworks.interfaces.i_component_2 import IComponent2
from pyswx.api.sldworks.interfaces.i_model_doc_extension import IModelDocExtension
from pyswx.api.sldworks.interfaces.i_configuration_manager import IConfigurationManager


class IAssemblyDoc(BaseInterface):
    def __init__(self, com_object):
        super().__init__()
        self.com_object = com_object

    def __repr__(self) -> str:
        return f"IAssemblyDoc({self.com_object})"

    @property
    def extension(self) -> IModelDocExtension:
        """
        Gets the IModelDocExtension object, which also allows access to the model document (like a IModelDoc2).

        Reference:
        https://help.solidworks.com/2024/english/api/sldworksapi/solidworks.interop.sldworks~solidworks.interop.sldworks.imodeldoc2~extension.html
        """
        return IModelDocExtension(self.com_object.Extension)

    @property
    def configuration_manager(self) -> IConfigurationManager:
        """
        Gets the IConfigurationManager object, which allows access to a configuration in a model.
        """
        return IConfigurationManager(self.com_object.ConfigurationManager)

    def show_configuration2(self, configuration_name: str) -> bool:
        """
        Shows the named configuration by switching to that configuration and making it the active configuration. 
        """
        result = self.com_object.ShowConfiguration2(configuration_name)
        return bool(result)

    def get_components(self, top_level_only: bool) -> List[IComponent2]:
        """
        Gets all of the components in the active configuration of this assembly.

        Reference:
        https://help.solidworks.com/2024/english/api/sldworksapi/solidworks.interop.sldworks~solidworks.interop.sldworks.iassemblydoc~getcomponents.html
        """
        in_top_level_only = VARIANT(VT_BOOL, top_level_only)

        com_object = self.com_object.GetComponents(in_top_level_only)
        return [IComponent2(i) for i in com_object]

    def get_path_name(self) -> Path:
        """
        Gets the full path name for this document, including the file name (like a IModelDoc2)

        Reference:
        https://help.solidworks.com/2024/english/api/sldworksapi/SolidWorks.Interop.sldworks~SolidWorks.Interop.sldworks.IModelDoc2~GetPathName.html
        """
        com_object = self.com_object.GetPathName
        return Path(com_object)

    def clear_selection2(self, clear_all: bool):
        """
        Clears the selection list (like a IModelDoc2).

        Reference:
        https://help.solidworks.com/2024/english/api/sldworksapi/SolidWorks.Interop.sldworks~SolidWorks.Interop.sldworks.IModelDoc2~ClearSelection2.html
        """
        in_clear_all = VARIANT(VT_BOOL, clear_all)
        self.com_object.ClearSelection2(in_clear_all)