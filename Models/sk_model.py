from Utilities.exceptions import SkCountNameException


class _SkChannel:
    def __init__(self, name: str = "", color: str = "", channel: int = None, is_comment: bool = False):
        self.name           = name
        self.color          = color
        self.channel        = channel
        self.is_comment     = is_comment

    def set(self, name, color, is_comment):
        """
        This method sets the values of the channel
        """
        self.name           = name
        self.color          = color
        self.is_comment     = is_comment

class _SkCard:
    def __init__(self, card_number):
        self.card_number    = card_number
        self.all_channels   = []

        for i in range(24):
            channel = _SkChannel(channel=i+1)
            self.all_channels.append(channel)

    def set_channel(self, name, color, channel_number, is_comment):
        """
        This method sets the values of the channel
        """
        for sk_channel in self.all_channels:
            if sk_channel.channel == channel_number:
                sk_channel.set(name, color, is_comment)

    def get_all_channels(self):
        return self.all_channels

class SkModel:
    def __init__(self):
        self.sk_list = []

    # ============================== CRUD ============================== #
    def add_sk_card(self):
        """
        This method add new sk card to the model
        """
        sk_card = _SkCard(len(self.sk_list) + 1)
        self.sk_list.append(sk_card)

    def get_sk_card(self, sk_number: int):
        """
        This method return the sk card that match with the sk_number
        """
        for sk in self.sk_list:
            if sk.card_number == sk_number:
                return sk

        return None

    def remove_sk(self, card_num):
        """
        This method removes sk card from the model
        """
        is_removed = False
        sk_to_remove = None

        for sk in self.sk_list:
            if sk.card_number == card_num and is_removed is False:
                sk_to_remove = sk
                is_removed = True
                continue
            if is_removed:
                sk.card_number = sk.card_number - 1

        self.sk_list.remove(sk_to_remove)

    def rename_move(self, old_name, new_name):
        """
        This method rename a move from all the sk cards in the model
        """
        for sk in self.sk_list:
            all_channels = sk.all_channels
            for channel in all_channels:
                if channel.name == old_name:
                    channel.name = new_name

    def remove_move(self, move_name):
        """
        This method set a removed move as comment
        """
        for sk in self.sk_list:
            for channel in sk.all_channels:
                if channel.name == move_name:
                    channel.is_comment = True

    # ============================== Logic ============================== #
    def set_channel(self, sk_num, name, color, channel, is_comment):
        """
        This method set channel of a sk card
        """
        for sk_card in self.sk_list:
            if sk_card.card_number == sk_num:
                sk_card.set_channel(name, color, channel, is_comment)

    def reset_sk_model(self):
        """
        This method removes all the data in the model
        """
        self.sk_list.clear()

    def is_empty(self):
        """
        This method check if the model has value
        :return: True if empty, False otherwise
        """
        if not self.sk_list:
            return True
        return False

    def is_valid(self):
        if self._is_names_valid() and self._is_color_valid():
            return True
        return False

    def _is_names_valid(self):
        """
        This method check if every name exist exactly like he should (T, TF is 3, P is 2, B, BF is 1)
        :return: True if names exist, Exception otherwise
        """
        dict_count = {}

        # Count the names
        for card in self.sk_list:
            for channel in card.all_channels:
                if channel.name != "-":
                    if channel.name in dict_count:
                        dict_count[channel.name] += 1
                    else:
                        dict_count[channel.name] = 1

        # Check if the counter is valid
        for key, val in dict_count.items():
            if key.startswith("k"):
                if val != 3:
                    raise SkCountNameException(f"המופע {key} מופיע {val} פעמים")
            elif key.startswith("p"):
                if val != 2:
                    raise SkCountNameException(f"המופע {key} מופיע {val} פעמים")
            elif key.startswith("B"):
                if val != 1:
                    raise SkCountNameException(f"המופע {key} מופיע {val} פעמים")

        return True

    def _is_color_valid(self):
        dict_count = {}

        for card in self.sk_list:
            for channel in card.all_channels:
                if channel.name != "":
                    if channel.name in dict_count:
                        if channel.color in dict_count[channel.name]:
                            raise SkCountNameException(f"המופע {channel.name} בעל מספר שגוי של הצבע ה-{self._color_name_to_icon(channel.color)}")
                        dict_count[channel.name].append(channel.color)
                    else:
                        dict_count[channel.name] = []
                        dict_count[channel.name].append(channel.color)

        return True

    def  _color_name_to_icon(self, color_name):
        return "🔴" if color_name == "hwRed200" else "🟢" if color_name == "hwGreen200" else "🟡" if color_name == "hwAmber200" else ""

    def get_data(self):
        formatted_data = []

        for card in self.sk_list:
            card_dict = {
                "card_number": card.card_number,
                "channels": []
            }
            for ch in card.all_channels:
                card_dict["channels"].append({
                    "channel": ch.channel,
                    "name": ch.name,
                    "color": ch.color,
                    "is_comment": ch.is_comment
                })
            formatted_data.append(card_dict)

        return formatted_data
