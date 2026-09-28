from Utilities.exceptions import InvalidImagesSP, DuplicateImageName, EmptyImageListMovesName, DuplicateImageNumber


class _Image:
    def __init__(self, name: str, num: int, skeleton: int, sp: int, is_police: bool, move_names_list: list):
        self.image_name = name
        self.image_num = num
        self.skeleton = skeleton
        self.sp = sp
        self.is_police = is_police
        self.move_names_list = move_names_list

    def set_sp(self, sp:int):
        self.sp = sp

    def set_sk(self, sk:int):
        self.skeleton = sk

    def set_img_num(self, img_num:int):
        self.image_num = img_num

class ImageModel:
    def __init__(self):
        self.all_images = []

    # ============================== CRUD ============================== #
    def new_image(self, name, num="0", skeleton="0", sp="0", is_police = False, move_names_list=None):
        """
        This method create a new image
        """
        if move_names_list is None:
            move_names_list = []
        self._is_image_exist(name)
        image = _Image(name, num, skeleton, sp, is_police, move_names_list)
        self.all_images.append(image)
        return True

    def set_sp(self, image_name, sp_num):
        for image in self.all_images:
            if image.image_name == image_name:
                image.set_sp(sp_num)
                return


    def get_images_by_sp(self):
        """
        This method return a list of images in the order of their stop point
        """
        image_list = []
        for i in range(len(self.all_images)):
            for image in self.all_images:
                if image.sp == i:
                    image_list.append(image.image_name)
                    break
        return image_list

    def get_sp_by_image(self, image_name):
        """
        This method return the sp (stop point) of the image
        """
        for image in self.all_images:
            if image.image_name == image_name:
                return image.sp
        return None

    def get_all_images_names(self):
        return [i.image_name for i in self.all_images]

    def update_move_assignment(self, image_name:str, move_name_arg:int):
        """
        This method append/remove move from image
        """
        for image in self.all_images:
            if image.image_name == image_name:
                if move_name_arg in image.move_names_list:
                    image.move_names_list.remove(move_name_arg)
                else:
                    image.move_names_list.append(move_name_arg)
                return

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

    def set_skeleton(self, name:str, skeleton:int):
        """
        This method set skeleton number to image
        """
        for image in self.all_images:
            if image.image_name == name:
                image.set_sk(skeleton)
                return

    def set_image_number(self, name:str, image_num:int):
        """
        This method set image number to image
        """
        for image in self.all_images:
            if image.image_name == name:
                image.set_img_num(image_num)
                return

    def remove_image(self, name:str):
        """
        This method removes image from the model
        """
        for image in self.all_images:
            if image.image_name == name:
                self.all_images.remove(image)
                return

    def _is_image_exist(self, name:str):
        for image in self.all_images:
            if image.image_name == name:
                raise DuplicateImageName("התמונה כבר קיימת במערכת")

    # ============================== Logic ============================== #
    def is_sp_valid(self):
        """
        This method check if the stop points of all the images are valid
        """
        is_found = True
        count = 0
        idx = 0

        while is_found:
            is_found = False
            for image in self.all_images:
                if image.sp == idx:
                    count += 1
                    is_found = True
                if count == len(self.all_images):
                    return
            idx += 1
        raise InvalidImagesSP("רצף נקודות ההחלטה לא תקין")

        # highest_sp = 0
        # for image in self.all_images:
        #     if highest_sp < image.sp:
        #         highest_sp = image.sp
        #
        # if highest_sp  == len(self.all_images)-1:
        #     return True
        # return False

    def is_valid(self):
        self.is_empty_moves()
        self._is_image_num_valid()

    def is_empty_moves(self):
        for image in self.all_images:
            if len(image.move_names_list) == 0:
                raise EmptyImageListMovesName(f"התמונה {image.image_name} ללא מופעים")

    def _is_image_num_valid(self):
        all_image_nums = [img.image_num for img in self.all_images]
        if not len(all_image_nums) == len(set(all_image_nums)):
            raise DuplicateImageNumber("קיימים מספרי תמונה כפולים")

    def reset_image_model(self):
        """
        This method clear all the data from the model
        """
        self.all_images.clear()

    def rename_move(self, old_name, new_name):
        """
        This method rename a move from all the images
        """
        for image in self.all_images:
            for i, move_name in enumerate(image.move_names_list):
                if move_name == old_name:
                    image.move_names_list[i] = new_name

    def remove_move(self, new_move_name):
        """
        This method removes a move from all the images in the model
        """
        for image in self.all_images:
            for move_name in image.move_names_list:
                if move_name == new_move_name:
                    image.move_names_list.remove(move_name)
                    continue

    def is_empty(self):
        """
        This method check if the model has value
        :return: True if empty, False otherwise
        """
        if not self.all_images:
            return True
        return False

    def get_data(self) -> list[dict]:
        """
        This method convert the data from the model to dictionary.
        """
        formatted_data = []

        for img in self.all_images:
            img_dict = {
                "name": img.image_name,
                "number": img.image_num,
                "skeleton": img.skeleton,
                "sp": img.sp,
                "is_police": img.is_police,
                "moves": img.move_names_list.copy()
            }
            formatted_data.append(img_dict)

        return formatted_data

