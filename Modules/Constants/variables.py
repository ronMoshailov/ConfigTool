import os

from Modules.Constants.enums import Authority


class Var:
    """
    This class contain all the global variables.
    """
    AUTHORITY           = None      # Enum: Authority.TEL_AVIV
    FULL_PROJECT_NAME   = None      # ta172 - HaShalom HaTayasim
    PROJECT_NAME        = None      # HaShalom HaTayasim
    PROJECT_NUMBER      = None      # ta172
    # IS_NEW_PROJECT  = None      #

    IS_INITIALIZED = False
    IS_PRODUCTION = True
    IS_DEBUGGING = False
    BASE_DIR = os.path.dirname(__file__)  # path of the file
    PROJECT_DIR = os.path.dirname(BASE_DIR)  # path of the project file

    @staticmethod
    def set_default_values(authority):
        if authority == Authority.TEL_AVIV:
            Var.PROJECT_NUMBER = "ta000"
            Var.AUTHORITY = Authority.TEL_AVIV
        elif authority == Authority.JERUSALEM:
            Var.PROJECT_NUMBER = "j0000"
            Var.AUTHORITY = Authority.JERUSALEM
        elif authority == Authority.NETIVEI_ISRAEL_FALCON:
            Var.PROJECT_NUMBER = "m0000"
            Var.AUTHORITY = Authority.NETIVEI_ISRAEL_FALCON

