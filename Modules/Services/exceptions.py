# Settings
class EmptyHistory(Exception):
    pass

# Moves
class MoveNotFound(Exception):
    pass

class InvalidMoveName(Exception):
    pass

class DuplicateMoveError(Exception):
    pass

# Matrix
class MissingMatrixCell(Exception):
    pass

# SK
class SkCardNotFound(Exception):
    pass

class SkCountNameException(Exception):
    pass

class SkCountColorException(Exception):
    pass

# IO24
class IO24CardNotFound(Exception):
    pass

# NTA PARAM
class PlanAlreadyExist(Exception):
    pass

############ END #######



# class CellNotFound(Exception):
#     pass




class DuplicatePhueError(Exception):
    pass


class InvalidValue(Exception):
    pass

class InvalidImagesSP(Exception):
    pass

class ControllerNotInitialized(Exception):
    pass



class EmptyScheduleException(Exception):
    pass

class ScheduleContinuousException(Exception):
    pass

class DuplicateImageName(Exception):
    pass

class EmptyImageListMovesName(Exception):
    pass

class DuplicateImageNumber(Exception):
    pass
