from Modules.Services.exceptions import ValidationError


class BaseController:
    """
    Base class for all controllers in the application (MVC).

    Connects a view and a model. Provides common operations: access to the model
    data, renaming/removing moves, showing/hiding the view, displaying errors
    and dialogs, and validating the model.

    Subclasses must implement show_view().
    """

    def __init__(self, view=None, model=None):
        """
        Initialize the controller.

        The view and model may be assigned later. Methods that need them raise
        an exception if they are still None when called.

        :param view: The view associated with this controller (BaseView subclass).
        :param model: The model associated with this controller.
        """
        self.view = view
        self.model = model

    # ============================== CRUD ============================== #
    def get_model_data(self) -> list[dict] | dict:
        """
        Retrieve the data from the model.

        :return: The model data, as a list of dictionaries or a single dictionary, depending on the model.
        :raises NotImplementedError: If the model has not been assigned.
        """
        self._is_model_exist()
        return self.model.get_data()

    def rename_move(self, old_name:str, new_name:str) -> None:
        """
        Rename an existing move in the model, or update its comment if needed.

        Used by the main controller.

        :param old_name: The current name of the move.
        :param new_name: The new name to assign to the move.
        :return: None
        :raises NotImplementedError: If the model has not been assigned.
        """
        self._is_model_exist()
        self.model.rename_move(old_name, new_name)

    def remove_move(self, move_name) -> None:
        """
        Remove a move from the model.

        Used by the main controller.

        :param move_name: The name of the move to remove.
        :return: None
        :raises NotImplementedError: If the model has not been assigned.
        """
        # Used By Main Controller
        self._is_model_exist()
        self.model.remove_move(move_name)

    # ============================== Logic ============================== #
    def hide_view(self) -> None:
        """
        Hide the associated view.

        :return: None
        :raises NotImplementedError: If the view has not been assigned.
        """
        self._is_view_exist()
        self.view.hide_view()

    def reset(self) -> None:
        """
        Reset the associated model to its initial state.

        :return: None
        :raises NotImplementedError: If the model has not been assigned.
        """
        self._is_model_exist()
        self.model.reset_model()

    def show_view(self) -> None:
        """
        Show the associated view.

        Abstract method: must be implemented by subclasses.

        :return: None
        :raises NotImplementedError: Always, if not overridden by a subclass.
        """
        raise NotImplementedError(f"{self.__class__.__name__} show_view method is not assigned!")

    def show_error(self, msg) -> None:
        """
        Show an error message in the associated view, then show the view.

        :param msg: The error message to display.
        :return: None
        :raises NotImplementedError: If the view has not been assigned, or if show_view() is not implemented.
        """
        self.view.show_error(msg)
        self.show_view()

    # def display_window(self, text: str | list[str]):
    #     """
    #     Show text (e.g. generated code) in a modal, read-only dialog of the view.
    #
    #     :param text: The text to display, as a single string or a list of strings (list items are joined without a separator).
    #     :return: None
    #     :raises NotImplementedError: If the view has not been assigned.
    #     """
    #     if isinstance(text, list):
    #         code = "".join(text)
    #
    #     self.view.display_dialog(code)


    # ============================== Validation ============================== #
    def is_locally_valid(self) -> bool:
        """
        Validate the model data locally (within this model only).

        Delegates to the model's is_locally_valid(). Models may also raise
        an exception instead of returning False when validation fails.

        :return: True if the model data is valid, False otherwise.
        :raises NotImplementedError: If the model has not been assigned.
        """
        try:
            self.model.is_valid()
            return True
        except ValidationError as e:
            print(str(e))
            self.view.show_error(str(e))
            self.show_view()
            return False

    def _is_model_exist(self):
        """
        Make sure a model is assigned to this controller.

        :return: None
        :raises NotImplementedError: If the model has not been assigned.
        """
        if self.model is None:
            raise NotImplementedError(f"{self.__class__.__name__} view is not assigned!")

    def _is_view_exist(self):
        """
        Make sure a view is assigned to this controller.

        :return: None
        :raises NotImplementedError: If the view has not been assigned.
        """
        if self.view is None:
            raise NotImplementedError(f"{self.__class__.__name__} view is not assigned!")

    # ============================== Debug ============================== #

    # ================================================================= #
    # ============================== END ============================== #
    # ================================================================= #
