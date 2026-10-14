class _IoChannel:
    def __init__(self, name: str = "", channel: int = None, is_comment: bool = False):
        self.name           = name
        self.channel        = channel

    def set(self, name, is_comment):
        """
        This method sets the values of the channel
        """
        self.name           = name

class _IoCard:
    def __init__(self, card_number):
        self.card_number    = card_number
        self.all_channels   = []

        for i in range(24):
            channel = _IoChannel(channel=i+1)
            self.all_channels.append(channel)

    def set_channel(self, name, channel_number, is_comment):
        """
        This method sets the values of the channel
        """
        for sk_channel in self.all_channels:
            if sk_channel.channel == channel_number:
                sk_channel.set(name, is_comment)

class Io24Model:
    def __init__(self):
        self.io_list = []

    # ============================== CRUD ============================== #
    def add_io_card(self):
        """
        This method add new io card to the model
        """
        io_card = _IoCard(len(self.io_list) + 1)
        self.io_list.append(io_card)

    def remove_io(self, card_num):
        """
        This method removes sk card from the model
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

    def update_channel(self, card_num, idx, value):

        for card in self.io_list:
            if card.card_number == card_num:
                for channel in card.all_channels:
                    if channel.channel == idx:
                        channel.name = value
                        return

    def rename_move(self, old_name:str, new_name:str):
        for io_card in self.io_list:
            for channel in io_card.all_channels:
                if channel.name == old_name:
                    channel.name.replace(old_name, new_name)
        # text = "abc hello abc world abc"
        # new_text = text.replace("abc", "xyz")
        # pass

    def remove_move(self, new_move_name):
        # TODO: Implement rename move for io24 model
        pass

    # def rename_move(self, old_name, new_name):
    #     """
    #     This method rename a move from all the sk cards in the model
    #     """
    #     for sk in self.sk_list:
    #         all_channels = sk.all_channels
    #         for channel in all_channels:
    #             if channel.name == old_name:
    #                 channel.name = new_name

    # def remove_move(self, move_name):
    #     """
    #     This method set a removed move as comment
    #     """
    #     for sk in self.sk_list:
    #         for channel in sk.all_channels:
    #             if channel.name == move_name:
    #                 channel.is_comment = True


    # ============================== Logic ============================== #
    def set_channel(self, var_name, card_number, channel, is_commented):
        """
        This method set channel of a sk card
        """
        for io_card in self.io_list:
            if io_card.card_number == card_number:
                io_card.set_channel(var_name, channel, is_commented)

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

    def print_data(self):
        for io in self.io_list:
            card_num = io.card_number
            channels = io.all_channels

            print(f"==== {card_num} ====")
            for channel in channels:
                if channel.name == "":
                    continue
                print(f"name: {channel.name:<30}, channel: {channel.channel:<10}, is_comment: {channel.is_comment:<10}")