from Controllers.base_controller import BaseController
from Modules.Services.exceptions import PlanAlreadyExist


class ParametersNTAController(BaseController):

    def __init__(self, view, model):
        super().__init__(view, model)

        self.add_zeros = False

        # Set View Methods
        self.view.add_plan_method = self.add_plan
        self.view.remove_plan_method = self.remove_plan
        self.view.add_sp_method = self.add_sp
        self.view.remove_sp_method = self.remove_sp
        self.view.set_parameter_for_all_plans_method = self.set_parameter_for_all_plans
        self.view.update_parameter_method = self.update_parameter
        self.view.add_zeros_method = self.set_add_zeros

    def show_view(self) -> None:
        self.view.show_view(self.model.get_data())

    # ============================== CRUD ============================== #
    def add_plan(self, plan_number: int) -> None:
        """
        Create new plan with the given plan number

        :param plan_number: Number plan to add
        """
        try:
            self.model.add_plan(plan_number)
            self.show_view()
        except PlanAlreadyExist as e:
            self.show_error(str(e))

    def is_add_zeros(self):
        return self.add_zeros

    def remove_plan(self, plan_number: int) -> None:
        """
        Remove plan with the given plan number

        :param plan_number: Number plan to remove
        """
        self.model.remove_plan(plan_number)
        self.show_view()

    def add_sp(self):
        """
        Add another SP for all the plans.
        """
        self.model.add_row()
        self.show_view()

    def remove_sp(self, idx) -> None:
        """
        Remove the SP for all the plans.

        :param idx: Index of the row to remove
        """
        FIRST = 7  # The first row to check for trio
        SIZE = 3  # The size of each trio

        # for the first
        if idx < FIRST:
            return

        start = FIRST + (idx - FIRST) // SIZE * SIZE

        self.model.remove_row(start)
        self.show_view()

    def set_parameter_for_all_plans(self, idx, value) -> None:
        """
        Set the given value in all the plans in idx

        :param idx: The index that should be changed
        :param value: The value to set
        """
        self.model.set_parameter_for_all_plans(idx, int(value))
        self.show_view()

    def update_parameter(self, p, idx, value):
        """
        Update the parameter for the given plan, index, value.

        :param p: Number of the plan
        :param idx: Index of the row (number row - 1)
        :param value: The new value
        """
        self.model.update_parameter(p, idx, value)
        self.show_view()

    def add_json_data(self, json_data: list[dict]):
        self.model.add_json_data(json_data)


    # ============================== Logic ============================== #
    def set_add_zeros(self, state):
        self.add_zeros = state

    # ============================== Validation ============================== #

    # ============================== Debug ============================== #

    # ================================================================= #
    # ============================== END ============================== #
    # ================================================================= #

