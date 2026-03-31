"""
SolidWorks public COM interfaces

Reference:
https://help.solidworks.com/2024/english/api/help_list.htm?id=2.2.1
"""

from pyswx.api.sldworks.interfaces.i_document_specification import IDocumentSpecification
from pyswx.api.sldworks.interfaces.i_sldworks import ISldWorks
from pyswx.api.sldworks.interfaces.i_assembly_doc import IAssemblyDoc
from pyswx.api.sldworks.interfaces.i_model_doc_2 import IModelDoc2
from pyswx.api.sldworks.interfaces.i_component_2 import IComponent2
from pyswx.api.sldworks.interfaces.i_body2 import IBody2
from pyswx.api.sldworks.interfaces.i_feature import IFeature
from pyswx.api.sldworks.interfaces.i_body_folder import IBodyFolder