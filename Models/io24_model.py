from Models.base_model import BaseModel
from Modules.Services.exceptions import IO24CardNotFound


class _IoChannel:
    def __init__(self, name: str = "", channel: int = None, code: str = "", is_special=False):
        self.name = name
        self.channel = channel
        self.code = code
        self.is_special = is_special

    # def set(self, name, code) -> None:
    #     """
    #     Sets the values of the channel
    #     """
    #     self.name = name
    #     self.code = code

class _IoCard:
    def __init__(self, card_number):
        self.card_number = card_number
        self.all_channels = []

        for i in range(24):
            channel = _IoChannel(channel=i+1)
            self.all_channels.append(channel)

    def get_channel_by_number(self, channel_number) -> _IoChannel | None:
        for channel in self.all_channels:
            if channel.channel == channel_number:
                return channel
        return None

    # def set_channel(self, name, channel_number) -> None:
    #     """
    #     Set value to a channel
    #     """
    #     for sk_channel in self.all_channels:
    #         if sk_channel.channel == channel_number:
    #             sk_channel.set(name, name)

class Io24Model(BaseModel):
    def __init__(self):
        super().__init__()
        self.io_list = []

    # ============================== CRUD ============================== #
    def init(self):
        # self.add_io_card()
        # self.update_channel(1, 14, "Ups Door Open", "SpecialInOuts.ups_door_open", True)
        # self.update_channel(1, 15, "Ups Failure", "SpecialInOuts.ups_failure", True)
        # self.update_channel(1, 16, "Ups Power Off", "SpecialInOuts.ups_power_off", True)
        pass

    def add_io_card(self) -> None:
        """
        Add new IO24 card to the model
        """
        io_card = _IoCard(len(self.io_list) + 1)
        self.io_list.append(io_card)

    def remove_io(self, card_num) -> None:
        """
        Removes IO24 card from the model

        :param card_num: Number of card to remove
        """
        is_removed = False
        io_to_remove = None

        for card in self.io_list:
            if card.card_number == card_num and is_removed is False:
                io_to_remove = card
                is_removed = True
                continue
            if is_removed:
                card.card_number = card.card_number - 1
        self.io_list.remove(io_to_remove)

    def _get_card_by_number(self, card_num) -> _IoCard | None:
        """
        Find IO24 card from the model that match the number card

        :param card_num: Number of card to find
        """
        for card in self.io_list:
            if card.card_number == card_num:
                return card
        raise IO24CardNotFound(f"{card_num} לא נמצא")

    def update_channel(self, card_num, idx, value, code, is_special) -> None:
        """
        Update the value of a channel

        :param card_num: Number of card to update
        :param idx: Number of index to update
        :param value: The name to update
        :param code: The code itself
        :param is_special: Boolean value that indicates if the channel is special
        """
        card = self._get_card_by_number(card_num)
        channel = card.get_channel_by_number(idx)
        channel.name = value
        channel.code = code
        channel.is_special = is_special

    # ============================== Validation ============================== #
    def is_valid(self):
        if len(self.io_list) == 0:
            raise IO24CardNotFound("לא קיים שום כרטיס IO24")

    # ============================== Logic ============================== #
    def rename_move(self, old_name:str, new_name:str):
        for io_card in self.io_list:
            for channel in io_card.all_channels:
                if channel.name == old_name:
                    channel.name.replace(old_name, new_name)


    def reset_model(self):
        """
        This method removes all the data in the model
        """
        self.io_list.clear()

    def get_data(self) -> list[dict]:
        """
        This method convert the data from the model to dictionary.
        """
        formatted_data = []

        for io in self.io_list:
            io_dict = {
                "card_number": io.card_number,
                "channels": []
            }
            for channel in io.all_channels:
                io_dict["channels"].append({
                    "name": channel.name,
                    "channel": channel.channel,
                    "code": channel.code,
                    "is_special": channel.is_special,
                })

            formatted_data.append(io_dict)

        return formatted_data

    def get_installed_channels(self):
        """
        This method convert the data from the model to dictionary.
        """
        # Used by main controller
        installed_channels = []

        for io in self.io_list:
            for channel in io.all_channels:
                if channel.name == "":
                    continue
                installed_channels.append(channel.name)

        return installed_channels

    # ============================== Logic ============================== #
