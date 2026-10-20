class BaseModel:
    def __init__(self):
        pass

    def is_locally_valid(self) -> bool:
        """

        :return: True if the local data is valid, False otherwise.
        """
        return True

    def rename_move(self, old_name:str, new_name:str):
        pass

    def remove_move(self, new_move_name):
        pass

