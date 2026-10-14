class _IoChannel:
    def __init__(self, name: str = "", channel: int = None):
        self.name           = name
        self.channel        = channel

    def set(self, name):
        """
        This method sets the values of the channel
        """
        self.name           = name

class Io64Model:
    def __init__(self):
        self.all_channels   = []

        for i in range(64):
            channel = _IoChannel(channel=i+1)
            self.all_channels.append(channel)

    def update_channel(self, channel, value):
        """
        This method sets the values of the channel
        """
        self.all_channels[channel].name = value

    def update_comment(self, state, channel):
        """
        This method sets the values of the channel
        """
        self.all_channels[channel].is_comment = state

    def reset_model(self):
        self.all_channels.clear()
        for i in range(64):
            channel = _IoChannel(channel=i+1)
            self.all_channels.append(channel)

    def get_all_channels(self):
        return self.all_channels

    def get_installed_channels(self):
        """
        This method convert the data from the model to dictionary.
        """
        installed_channels = []

        for channel in self.all_channels:
            if channel.name == "":
                continue
            installed_channels.append(channel.name)

        return installed_channels

    def print_data(self):
        channels = self.all_channels

        print(f"==== IO64 ====")
        for channel in channels:
            if channel.name == "":
                continue
            print(f"name: {channel.name:<30}, channel: {channel.channel:<10}, is_comment: {channel.is_comment:<10}, comment: {channel.comment}")

    def get_data(self) -> list[dict]:
        """
        This method convert the data from the model to dictionary.
        """
        formatted_data = []

        for io in self.all_channels:
            io_dict = {
                "channel": io.channel,
                "name": io.name,
            }

            formatted_data.append(io_dict)

        return formatted_data




    def rename_move(self, old_name:str, new_name:str):
        # TODO: Implement rename move for io24 model
        pass

    def remove_move(self, new_move_name):
        # TODO: Implement rename move for io24 model
        pass














# class Io64Model:
#     def __init__(self):
#         self.io64_card = _IoCard()

    # ============================== CRUD ============================== #
    # def add_io_card(self):
    #     """
    #     This method add new io card to the model
    #     """
    #     io_card = _IoCard(len(self.io_list) + 1)
    #     self.io_list.append(io_card)


    # def remove_card_sk(self, card_num):
    #     """
    #     This method removes sk card from the model
    #     """
    #     is_removed = False
    #     io_to_remove = None
    #
    #     for card in self.io_list:
    #         if card.card_number == card_num and is_removed is False:
    #             io_to_remove = card
    #             is_removed = True
    #             continue
    #         if is_removed:
    #             card.card_number = card.card_number - 1
    #
    #     self.io_list.remove(io_to_remove)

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
    # def set_channel(self, var_name, channel, is_commented, comment):
    #     """
    #     This method set channel of a sk card
    #     """
    #     self.io64_card.set_channel(var_name, channel, is_commented, comment)

    # def reset_io64_model(self):
    #     """
    #     This method removes all the data in the model
    #     """
    #     self.all_channels.clear()

