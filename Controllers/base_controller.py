from PyQt6.QtWidgets import QVBoxLayout, QPlainTextEdit, QDialog


class BaseController:
    def __init__(self, view=None, model=None):
        self.view = view
        self.model = model

    # ============================== CRUD ============================== #
    def get_model_data(self) -> list[dict] | dict:
        """
        Retrieves the data from the model.

        :return: A list of dictionaries containing the model data.
        """
        return self.model.get_data()

    def rename_move(self, old_name:str, new_name:str) -> None:
        """
        Renames an existing move name in the model or set in comment if needed.
        Used by the main controller.

        :param old_name: The current name of the move.
        :param new_name: The new name to assign to the move.
        :return: None
        """
        self.model.rename_move(old_name, new_name)

    def remove_move(self, move_name) -> None:
        """
        Removes a move from the model.
        Used by the main controller.

        :param move_name: The name of the move to remove.
        :return: None
        """
        # Used By Main Controller
        self.model.remove_move(move_name)

    # ============================== Logic ============================== #
    def hide_view(self) -> None:
        """
        Hides the associated view.

        :return: None
        :raises NotImplementedError: If the view has not been assigned yet.
        """
        if self.view is None:
            raise NotImplementedError(f"{self.__class__.__name__} view is not assigned!")
        self.view.hide_view()

    def reset(self) -> None:
        """
        Resets the associated model.

        :return: None
        :raises NotImplementedError: If the model has not been assigned yet.
        """
        if self.model is None:
            raise NotImplementedError(f"{self.__class__.__name__} view is not assigned!")
        self.model.reset_model()

    def show_view(self) -> None:
        """
        Show associated view.

        :return: None
        """
        raise NotImplementedError(f"{self.__class__.__name__} show_view method is not assigned!")

    def show_error(self, msg) -> None:
        """
        Show error message in the associated view and open the view.

        :return: None
        """
        self.view.show_error(msg)
        self.show_view()

    def display_window(self, text):

        if isinstance(text, list):
            code = "".join(text)

        self.view.display_window(code)


    # ============================== Validation ============================== #
    def is_locally_valid(self) -> bool:
        """
        Validates the data of the model.

        By default, returns None. Subclasses or models may override
        this or perform strict checks that raise exceptions upon failure.
        """
        return self.model.is_locally_valid()

    # ============================== Debug ============================== #

    # ================================================================= #
    # ============================== END ============================== #
    # ================================================================= #
