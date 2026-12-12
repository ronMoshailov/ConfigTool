from Modules.Constants.enums import StageExtType
from Modules.Services.exceptions import DuplicateImageName, EmptyImageListMovesName, DuplicateImageNumber


class _Image:
    def __init__(self, name: str, num: int, skeleton: int, sp: int, is_police: bool, move_names_list: list):
        self.image_name = name
        self.image_num = num
        self.skeleton = skeleton
        self.sp = sp
        self.is_police = is_police
        self.move_names_list = move_names_list
        self.min_ext = None
        self.max_ext = None


class ImageModel:
    def __init__(self):
        self.all_images = []

    # ============================== CRUD ============================== #
    def add_new_image(self, name, num=0, skeleton=0, sp=0, is_police=False, move_names_list=None) -> None:
        """
        Create new image for the model

        :param name: Name of the image
        :param num: Number of the image
        :param skeleton: Skeleton time
        :param sp: Stop point
        :param is_police: Is the police program will stop on this image
        :param move_names_list: Move list
        """
        if name.isdigit():
            return

        self._is_image_exist(name)

        if move_names_list is None:
            move_names_list = []

        if num == 0:
            if name == "EQA":
                num = 11
            else:
                base_name = name[0].upper()
                base_num = (ord(base_name) - ord('A') + 1) * 10

                if name == base_name:
                    num = base_num
                else:
                    used_nums = {image.image_num for image in self.all_images}

                    num = base_num + 1
                    while num in used_nums:
                        num += 1

        image = _Image(name, num, skeleton, sp, is_police, move_names_list)

        self.all_images.append(image)

    def get_all_images_names(self) -> list[str]:
        """
        Return all image names in the model
        """
        return [img.image_name for img in self.all_images]

    def _get_image_by_name(self, name: str) -> _Image | None:
        """
        Search image that match the name

        :param name: Name of the image
        """
        for img in self.all_images:
            if img.image_name == name:
                return img
        return None

    def set_sp(self, image_name: str, sp_num: int):
        """
        Update the stop point of the image

        :param image_name: Name of the image
        :param sp_num: New value of the stop point
        """
        image = self._get_image_by_name(image_name)
        if image is None:
            return
        image.sp = sp_num

    def set_skeleton(self, name:str, skeleton:int):
        """
        Update the skeleton time of the image

        :param name: Name of the image
        :param skeleton: New value of the skeleton time
        """
        image = self._get_image_by_name(name)
        if image is None:
            return
        image.skeleton = skeleton

    def set_image_number(self, name:str, image_num:int):
        """
        Update the image number of the image

        :param name: Name of the image
        :param image_num: New number for the image
        """
        image = self._get_image_by_name(name)
        if image is None:
            return
        image.image_num = image_num

    def update_move_assignment(self, image_name:str, move_name_arg:int):
        """
        Update the image number of the image

        :param image_name: Name of the image
        :param move_name_arg: Name of the move to append/remove
        """
        image = self._get_image_by_name(image_name)
        if image is None:
            return

        if move_name_arg in image.move_names_list:
            image.move_names_list.remove(move_name_arg)
        else:
            image.move_names_list.append(move_name_arg)

    def update_ext(self, image_name:str, type_text: str, is_min_nax: str):
        image = self._get_image_by_name(image_name)
        if image is None:
            return

        if "min" in is_min_nax.lower():
            image.min_ext = StageExtType.get_key_by_value(type_text)
        elif "max" in is_min_nax.lower():
            image.max_ext = StageExtType.get_key_by_value(type_text)
        else:
            raise Exception("The 'is_min_nax' argument has invalid value")

    def remove_image(self, name:str) -> None:
        """
        Remove the image from the model

        :param name: Name of the image
        """
        image = self._get_image_by_name(name)
        if image is None:
            return
        self.all_images.remove(image)

    # ============================== Logic ============================== #
    def _is_image_exist(self, name:str) -> None:
        """
        Check if the image is already exist in the model

        :param name: Name of the image
        """
        image = self._get_image_by_name(name)
        if image is None:
            return
        raise DuplicateImageName("התמונה כבר קיימת במערכת")

    def reset_model(self):
        """
        Clear all the data from the model
        """
        self.all_images.clear()

    def rename_move(self, old_name: str, new_name: str):
        """
        Rename a move from all the images
        """
        for image in self.all_images:
            for i, move_name in enumerate(image.move_names_list):
                if move_name == old_name:
                    image.move_names_list[i] = new_name

    def remove_move(self, name:str) -> None:
        """
        Removes a move from all the images in the model
        """
        for image in self.all_images:
            for move_name in image.move_names_list:
                if move_name == name:
                    image.move_names_list.remove(move_name)
                    continue

    def get_data(self) -> list[dict]:
        """
        Convert the data from the model to dictionary.
        """
        formatted_data = []

        for img in self.all_images:
            img_dict = {
                "name": img.image_name,
                "number": img.image_num,
                "skeleton": img.skeleton,
                "sp": img.sp,
                "is_police": img.is_police,
                "moves": img.move_names_list.copy(),
                "min_ext": img.min_ext,
                "max_ext": img.max_ext,
            }
            formatted_data.append(img_dict)

        return formatted_data

    # ============================== Validation ============================== #
    def is_valid(self) -> None:
        """
        Manage the flow of the validation of the model
        """
        self.is_empty_moves()
        self._is_image_num_valid()

    def is_empty_moves(self) -> None:
        """
        Validate if the image have no moves assigned
        """
        for image in self.all_images:
            if len(image.move_names_list) == 0:
                raise EmptyImageListMovesName(f"התמונה {image.image_name} ללא מופעים")

    def _is_image_num_valid(self) -> None:
        """
        Validate if the image number are unique
        """
        all_image_nums = [img.image_num for img in self.all_images]
        if not len(all_image_nums) == len(set(all_image_nums)):
            raise DuplicateImageNumber("קיימים מספרי תמונה כפולים")

    # ============================== Debug ============================== #
    def is_empty(self) -> bool:
        """
        Check if the model has values
        """
        if not self.all_images:
            return True
        return False

    # ================================================================= #
    # ============================== END ============================== #
    # ================================================================= #













    # def get_images_by_sp(self):
    #     """
    #     This method return a list of images in the order of their stop point
    #     """
    #     image_list = []
    #     for i in range(len(self.all_images)):
    #         for image in self.all_images:
    #             if image.sp == i:
    #                 image_list.append(image.image_name)
    #                 break
    #     return image_list

    # def get_sp_by_image(self, image_name):
    #     """
    #     This method return the sp (stop point) of the image
    #     """
    #     for image in self.all_images:
    #         if image.image_name == image_name:
    #             return image.sp
    #     return None



    # def update_image(self, name, skeleton_num, image_number, move_names_list):
    #     """
    #     This method append/remove move from image
    #     """
    #     for image in self.all_images:
    #         if image.image_name == name:
    #             image.move_names_list = move_names_list
    #             image.image_num = image_number
    #             image.skeleton = skeleton_num
    #             return




    # ============================== Logic ============================== #
    # def is_sp_valid(self):
    #     """
    #     This method check if the stop points of all the images are valid
    #     """
    #     is_found = True
    #     count = 0
    #     idx = 0
    #
    #     while is_found:
    #         is_found = False
    #         for image in self.all_images:
    #             if image.sp == idx:
    #                 count += 1
    #                 is_found = True
    #             if count == len(self.all_images):
    #                 return
    #         idx += 1
    #     raise InvalidImagesSP("רצף נקודות ההחלטה לא תקין")

        # highest_sp = 0
        # for image in self.all_images:
        #     if highest_sp < image.sp:
        #         highest_sp = image.sp
        #
        # if highest_sp  == len(self.all_images)-1:
        #     return True
        # return False






