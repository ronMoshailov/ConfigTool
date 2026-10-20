from Models.base_model import BaseModel


class _IoChannel:
    def __init__(self, name: str = "", channel: int = None):
        self.name = name
        self.channel = channel

    def set(self, name):
        """
        This method sets the values of the channel
        """
        self.name = name

class Io64Model(BaseModel):
    def __init__(self):
        super().__init__()
        self.all_channels   = []

        for i in range(64):
            channel = _IoChannel(channel=i+1)
            self.all_channels.append(channel)

    # ============================== CRUD ============================== #
    def update_channel(self, channel, value):
        """
        This method sets the values of the channel
        """
        self.all_channels[channel].name = value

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

