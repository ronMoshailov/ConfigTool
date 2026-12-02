from Models.base_model import BaseModel
from Modules.Constants.enums import TrafficColor
from Modules.Services.exceptions import SkCountNameException, SkCardNotFound, SkCountColorException


class _SkChannel:
    def __init__(self, name: str = "", color: TrafficColor = TrafficColor.NONE, channel: int = None, is_comment: bool = False):
        self.name           = name
        self.color          = color
        self.channel        = channel
        # self.is_comment     = is_comment

    # ============================== CRUD ============================== #
    def set(self, name: str, color: TrafficColor, is_comment: bool) -> None:
        """
        Sets the values to the channel
        """
        self.name           = name
        self.color          = color
        # self.is_comment     = is_comment

    def clear(self) -> None:
        """
        Clear all the data of this channel
        Fill with empty values
        """
        self.name = ""
        self.color = TrafficColor.NONE
        # self.is_comment = False

class _SkCard:
    def __init__(self, card_number: int):
        self.card_number = card_number
        self.all_channels = []

        for i in range(24):
            channel = _SkChannel(channel=i+1)
            self.all_channels.append(channel)

    # ============================== CRUD ============================== #
    def get_channel(self, channel_num: int) -> _SkChannel | None:
        """
        Search for channel that fit the channel number

        :param channel_num: number of the channel
        """
        for channel in self.all_channels:
            if channel.channel == channel_num:
                return channel
        return None

    def get_all_channels(self) -> list[_SkChannel]:
        """
        Get all channels of the card
        """
        return self.all_channels

    def clear_channel(self, channel_num) -> None:
        """
        Clear all the data of this channel

        :param channel_num: Number of channel of clear
        """
        channel = self.get_channel(channel_num)
        channel.clear()

    def set_channel(self, name: str, color: TrafficColor, channel_number: int, is_comment: bool = None):
        """
        Sets the values to the channel
        """
        channel = self.get_channel(channel_number)
        channel.set(name, color, is_comment)

class SkModel(BaseModel):
    def __init__(self):
        super().__init__()
        self.sk_list = []

    # ============================== CRUD ============================== #
    def add_sk_card(self) -> None:
        """
        Add new sk card to the model
        """
        # Used by controller
        sk_card = _SkCard(len(self.sk_list) + 1)
        self.sk_list.append(sk_card)

    def get_sk_card(self, sk_number: int) -> _SkCard:
        """
        Get the sk card that match with the sk_number
        """
        for sk in self.sk_list:
            if sk.card_number == sk_number:
                return sk
        raise SkCardNotFound(f"כרטיס sk{sk_number} לא נמצא במודל")

    def update_name(self, card_number: int, channel_num: int, text: str) -> None:
        """
        Update the name of the channel.
        Fix the color if needed depend of the name.

        :param card_number: Number of the sk card
        :param channel_num: Number of the channel
        :param text: new value for the channel
        """
        # Used by controller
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

    def auto_update_name(self, card_number: int, channel_num: int, text: str) -> None:
        """
        Update the name of the channel.
        Fix the color if needed depend of the name.

        :param card_number: Number of the sk card
        :param channel_num: Number of the channel
        :param text: new value for the channel
        """
        # Used by controller
        card = self.get_sk_card(card_number)

        if text == "-":
            card.clear_channel(channel_num)
            return

        if text.startswith("k"):
            # channel 1
            channel1 = card.get_channel(channel_num)
            channel1.name = text
            channel1.color = TrafficColor.RED

            # channel 2
            channel_num += 1
            if channel_num > 24:
                channel_num -= 24
                try:
                    card = self.get_sk_card(card_number+1)
                except SkCardNotFound as e:
                    self.add_sk_card()
                    card = self.get_sk_card(card_number+1)
            channel2 = card.get_channel(channel_num)
            channel2.name = text
            channel2.color = TrafficColor.YELLOW

            # channel 3
            channel_num += 1
            if channel_num > 24:
                channel_num -= 24
                try:
                    card = self.get_sk_card(card_number+1)
                except SkCardNotFound as e:
                    self.add_sk_card()
                    card = self.get_sk_card(card_number+1)
            channel3 = card.get_channel(channel_num)
            channel3.name = text
            channel3.color = TrafficColor.GREEN

        if text.startswith("p"):
            # channel 1
            channel1 = card.get_channel(channel_num)
            channel1.name = text
            channel1.color = TrafficColor.RED

            # channel 2
            channel_num += 1
            if channel_num > 24:
                channel_num -= 24
                try:
                    card = self.get_sk_card(card_number+1)
                except SkCardNotFound as e:
                    self.add_sk_card()
                    card = self.get_sk_card(card_number+1)

            channel2 = card.get_channel(channel_num)
            channel2.name = text
            channel2.color = TrafficColor.GREEN

        if text.startswith("B"):
            channel1 = card.get_channel(channel_num)
            channel1.name = text
            channel1.color = TrafficColor.YELLOW

    def update_color(self, card_number: int, channel_num: int) -> None:
        """
        Update the color to the next color depend on the name of the move

        :param card_number: number of the sk card
        :param channel_num: number of the channel
        """
        # Used by controller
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
        # """
        # Swap the state in the comment field.
        #
        # :param card_number: Number of the sk card
        # :param row_num: number of the channel
        # """
        # card = self.get_sk_card(card_number)
        # all_channels = card.get_all_channels()
        # all_channels[row_num].is_comment = not all_channels[row_num].is_comment
        pass

    def remove_sk(self, card_num: int) -> None:
        """
        Removes sk card from the model

        :param card_num: number of the sk card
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

    # ============================== Logic ============================== #
    def _next_color_traffic(self, color: TrafficColor) -> TrafficColor:
        """
        Get the next color of traffic move

        :param color: Current color of the move
        """
        nxt_color = {TrafficColor.RED: TrafficColor.YELLOW, TrafficColor.YELLOW: TrafficColor.GREEN, TrafficColor.GREEN: TrafficColor.RED, TrafficColor.NONE: TrafficColor.RED}.get(color, TrafficColor.RED)
        return nxt_color

    def _next_color_pedestrian(self, color: TrafficColor) -> TrafficColor:
        """
        Get the next color of pedestrian move

        :param color: Current color of the move
        """
        nxt_color = {TrafficColor.RED: TrafficColor.GREEN, TrafficColor.GREEN: TrafficColor.RED, TrafficColor.NONE: TrafficColor.RED}.get(color, TrafficColor.RED)
        return nxt_color

    def _next_color_blinker(self, color: TrafficColor) -> TrafficColor:
        """
        Get the next color of a blinker move

        :param color: Current color of the move
        """
        return TrafficColor.YELLOW

    def rename_move(self, old_name, new_name) -> None:
        """
        Rename a move from all the sk cards in the model
        """
        for sk in self.sk_list:
            all_channels = sk.all_channels
            for channel in all_channels:
                if channel.name == old_name:
                    channel.name = new_name

    def remove_move(self, move_name) -> None:
        """
        This method set a removed move as comment
        """
        # Used by Main Controller
        for sk in self.sk_list:
            for channel in sk.all_channels:
                if channel.name == move_name:
                    channel.name = ""
                    channel.color = TrafficColor.NONE
                    # channel.is_comment = True

    def reset_model(self) -> None:
        """
        This method removes all the data in the model
        """
        # Used by Main Controller
        self.sk_list.clear()

    def get_data(self) -> list[dict]:
        """
        Return the data of the model in the dictionary
        """
        # Used by Controller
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
                    "is_comment": None # ch.is_comment
                })
            formatted_data.append(card_dict)

        return formatted_data

    def _color_name_to_icon(self, color: TrafficColor) -> str:
        """
        Return the icon of the color

        :param color: object that present the color
        """
        return "🔴" if color == TrafficColor.RED else "🟢" if color == TrafficColor.GREEN else "🟡" if color == TrafficColor.YELLOW else ""

    def auto_sort(self, all_moves_name):
        self.reset_model()
        self.add_sk_card()

        channel = 1
        card = 1

        for move in all_moves_name:
            if channel > 24:
                channel -= 24
                card += 1

            while len(self.sk_list) < card:
                self.add_sk_card()

            self.auto_update_name(card, channel, move)

            if move.startswith("k"):
                channel += 3
            elif move.startswith("p"):
                channel += 2
            else:
                channel += 1


    # ============================== Validation ============================== #
    def is_valid(self) -> bool:
        """
        Check if the data in the model is valid
        """
        # Used by Controller
        if self._is_names_valid() and self._is_color_valid() and self._is_empty():
            return True
        return False

    def _is_empty(self):
        if len(self.sk_list) == 0:
            raise SkCardNotFound("לא קיים שום כרטיס SK")
        return True

    def _is_names_valid(self) -> bool:
        """
        Check if every name exist exactly like he should (T, TF is 3, P is 2, B, BF is 1)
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

    def _is_color_valid(self) -> bool:
        """
        Check if each move has exactly the colors he should have
        """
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
    def set_channel_debug(self, card_number: int, channel: int, move_name: str, color: TrafficColor, is_commented: bool=None) -> None:
        """
        Set directly the values to the model.
        Used for debugging.

        :param card_number: number of the card
        :param channel: number of the channel
        :param move_name: name of the move
        :param color: object that present the color
        :param is_commented: state if in comment (in comment so not needed)
        """
        card = self.sk_list[card_number-1]
        channels = card.all_channels
        channel = channels[channel-1]

        channel.name = move_name
        channel.color = color
        # channel.is_comment = is_commented

    def is_empty(self) -> bool:
        """
        This method check if the model has value
        """
        if not self.sk_list:
            return True
        return False
