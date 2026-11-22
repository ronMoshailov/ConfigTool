from Models.base_model import BaseModel


class _IoChannel:
    def __init__(self, name: str = "", code: str = "", channel: int = None, is_special: bool = False) -> None:
        self.name = name
        self.code = code
        self.channel = channel
        self.is_special = is_special

    # def set(self, name):
    #     """
    #     This method sets the values of the channel
    #     """
    #     self.name = name

class Io64Model(BaseModel):
    def __init__(self):
        super().__init__()
        self.all_channels   = []

        for i in range(64):
            channel = _IoChannel(channel=i+1)
            self.all_channels.append(channel)

    def init(self):
        self.update_channel( 1, "Flash", "PoliceKeyboard.Flash", True)
        self.update_channel( 2, "Dark", "PoliceKeyboard.Dark", True)
        self.update_channel( 3, "Automat", "PoliceKeyboard.Automat", True)
        self.update_channel( 4, "Hand", "PoliceKeyboard.Hand", True)
        self.update_channel( 5, "FS", "PoliceKeyboard.FS", True)
        self.update_channel( 6, "Red", "PoliceKeyboard.Red", True)
        self.update_channel( 7, "Door_N_O", "PoliceKeyboard.Door_N_O", True)
        self.update_channel( 8, "Door_N_C", "PoliceKeyboard.Door_N_C", True)

        self.update_channel(33, "Led_Flash", "PoliceKeyboard.Led_Flash", True)
        self.update_channel(34, "Led_Dark", "PoliceKeyboard.Led_Dark", True)
        self.update_channel(35, "Led_Automat", "PoliceKeyboard.Led_Automat", True)
        self.update_channel(36, "Led_Hand", "PoliceKeyboard.Led_Hand", True)
        self.update_channel(37, "FS_ready", "PoliceKeyboard.FS_ready", True)
        self.update_channel(38, "cc_connect", "Signs.cc_connect", True)
        self.update_channel(39, "checkPuls", "SpecialInOuts.checkPuls", True)
        self.update_channel(40, "OffsetSY", "GreenWave.Led_OffsetSY", True)
        self.update_channel(41, "GWfail", "GreenWave.Led_GWfail", True)
        self.update_channel(42, "GWactive", "GreenWave.Led_GWactive", True)

    # ============================== CRUD ============================== #
    def update_channel(self, channel, name, code, is_special: bool = False):
        """
        This method sets the values of the channel
        """
        self.all_channels[channel].name = name
        self.all_channels[channel].code = code
        self.all_channels[channel].is_special = is_special

    # ============================== Logic ============================== #
    def reset_model(self) -> None:
        """
        Reset all the data on the model
        Remove the list of the channels and recreate them back with empty values
        """
        # Used by main controller
        self.all_channels.clear()
        for i in range(64):
            channel = _IoChannel(channel=i+1)
            self.all_channels.append(channel)

    def get_installed_channels(self) -> list[str]:
        """
        This method convert the data from the model to dictionary.
        """
        # Used by main controller
        installed_channels = []

        for channel in self.all_channels:
            if channel.name == "":
                continue
            installed_channels.append(channel.name)

        return installed_channels

    def get_data(self) -> list[dict]:
        """
        Convert the data from the model to dictionary.
        """
        formatted_data = []

        for io in self.all_channels:
            io_dict = {
                "channel": io.channel,
                "name": io.name,
            }
            formatted_data.append(io_dict)

        return formatted_data

