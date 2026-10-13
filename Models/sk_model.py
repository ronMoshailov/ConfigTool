from Utilities.enums import TrafficColor
from Utilities.exceptions import SkCountNameException, SkCardNotFound, SkCountColorException


class _SkChannel:
    def __init__(self, name: str = "", color: TrafficColor = TrafficColor.NONE, channel: int = None, is_comment: bool = False):
        self.name           = name
        self.color          = color
        self.channel        = channel
        self.is_comment     = is_comment

    def set(self, name: str, color: TrafficColor, is_comment: bool):
        """
        This method sets the values of the channel
        """
        self.name           = name
        self.color          = color
        self.is_comment     = is_comment

    def clear(self):
        self.name = ""
        self.color = TrafficColor.NONE
        self.is_comment = False

class _SkCard:
    def __init__(self, card_number: int):
        self.card_number = card_number
        self.all_channels = []

        for i in range(24):
            channel = _SkChannel(channel=i+1)
            self.all_channels.append(channel)

    def get_channel(self, channel_num: int):
        for channel in self.all_channels:
            if channel.channel == channel_num:
                return channel
        return None

    def set_channel(self, name: str, color: TrafficColor, channel_number: int, is_comment: bool):
        """
        This method sets the values of the channel
        """
        channel = self.get_channel(channel_number)
        channel.set(name, color, is_comment)

    def get_all_channels(self):
        return self.all_channels

    def clear_channel(self, channel_num):
        channel = self.get_channel(channel_num)
        channel.clear()

class SkModel:
    def __init__(self):
        self.sk_list = []

    # ============================== CRUD ============================== #
    def add_sk_card(self) -> None:
        """
        This method add new sk card to the model
        """
        sk_card = _SkCard(len(self.sk_list) + 1)
        self.sk_list.append(sk_card)

    def remove_sk(self, card_num: int) -> None:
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

    def update_name(self, card_number: int, channel_num: int, text: str) -> None:
        """
        This method update the name of the channel and fix the color if needed.

        :param card_number: Number of the sk card
        :param row_num: Number of the channel
        :param text: new value for the channel
        """
        card = self.get_sk_card(card_number)

        if text == "-":
            card.clear_channel(channel_num)
            return

        channel = card.get_channel(channel_num)

        # name
        channel.name = text

        # fix color
        if text.startswith("k") or text.startswith("p"):
            channel.color = TrafficColor.RED
        elif text.startswith("B"):
            channel.color = TrafficColor.YELLOW

    def update_color(self, card_number: int, channel_num: int) -> None:
        card = self.get_sk_card(card_number)
        all_channels = card.get_all_channels()

        move_name = all_channels[channel_num].name
        color = all_channels[channel_num].color

        if move_name == "":
            return

        nxt_color = TrafficColor.ERROR
        if move_name.startswith("k"):
            nxt_color = self._next_color_traffic(color)
        elif move_name.startswith("p"):
            nxt_color = self._next_color_pedestrian(color)
        elif move_name.startswith("B"):
            nxt_color = self._next_color_blinker(color)

        all_channels[channel_num].color = nxt_color

    def update_comment(self, card_number: int, row_num: int) -> None:
        """
        This method swap the state in the comment field.

        :param card_number: Number of the sk card
        :param row_num: number of the channel
        """
        card = self.get_sk_card(card_number)
        all_channels = card.get_all_channels()

        all_channels[row_num].is_comment = not all_channels[row_num].is_comment

    # ============================== Logic ============================== #
    def _next_color_traffic(self, color: TrafficColor) -> TrafficColor:
        nxt_color = {TrafficColor.RED: TrafficColor.YELLOW, TrafficColor.YELLOW: TrafficColor.GREEN, TrafficColor.GREEN: TrafficColor.RED, TrafficColor.NONE: TrafficColor.RED}.get(color, TrafficColor.RED)
        return nxt_color

    def _next_color_pedestrian(self, color: TrafficColor) -> TrafficColor:
        nxt_color = {TrafficColor.RED: TrafficColor.GREEN, TrafficColor.GREEN: TrafficColor.RED, TrafficColor.NONE: TrafficColor.RED}.get(color, TrafficColor.RED)
        return nxt_color

    def _next_color_blinker(self, color: TrafficColor) -> TrafficColor:
        return TrafficColor.YELLOW

    def get_sk_card(self, sk_number: int):
        """
        This method return the sk card that match with the sk_number
        """
        for sk in self.sk_list:
            if sk.card_number == sk_number:
                return sk
        raise SkCardNotFound(f"כרטיס sk{sk_number} לא נמצא במודל")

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
                    # channel.name = ""
                    channel.is_comment = True

    def reset_model(self):
        """
        This method removes all the data in the model
        """
        self.sk_list.clear()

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

    def _color_name_to_icon(self, color_name):
        return "🔴" if color_name == TrafficColor.RED else "🟢" if color_name == TrafficColor.GREEN else "🟡" if color_name == TrafficColor.YELLOW else ""

    # ============================== Validation ============================== #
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
                            raise SkCountColorException(f"המופע {channel.name} בעל מספר שגוי של הצבע ה-{self._color_name_to_icon(channel.color)}")
                        dict_count[channel.name].append(channel.color)
                    else:
                        dict_count[channel.name] = []
                        dict_count[channel.name].append(channel.color)

        return True

    # ============================== Debug ============================== #
    def set_channel_debug(self, card_number: int, channel: int, move_name: str, color: TrafficColor, is_commented: bool) -> None:
        """
        This method set directly the values.
        Used for debugging.

        :param card_number: card number
        :param channel: channel number
        :param move_name: move name
        :param color: color type
        :param is_commented: state if in comment
        """
        card = self.sk_list[card_number-1]
        channels = card.all_channels
        channel = channels[channel-1]

        channel.name = move_name
        channel.color = color
        channel.is_comment = is_commented

    def is_empty(self):
        """
        This method check if the model has value
        :return: True if empty, False otherwise
        """
        if not self.sk_list:
            return True
        return False
