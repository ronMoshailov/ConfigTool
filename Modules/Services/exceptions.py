# Parent Exception
class ValidationError(Exception):
    pass

# Settings
class EmptyHistory(ValidationError):
    pass

# Moves
class MoveNotFound(ValidationError):
    pass

class InvalidMoveName(ValidationError):
    pass

class DuplicateMoveError(ValidationError):
    pass

# Matrix
class MissingMatrixCell(ValidationError):
    pass

# SK
class SkCardNotFound(ValidationError):
    pass

class SkCountNameException(ValidationError):
    pass

class SkCountColorException(ValidationError):
    pass

# IO24
class IO24CardNotFound(ValidationError):
    pass

# NTA PARAM
class PlanAlreadyExist(ValidationError):
    pass

############ END #######



# class CellNotFound(ValidationError):
#     pass




class DuplicatePhueError(ValidationError):
    pass


class InvalidValue(ValidationError):
    pass

class InvalidImagesSP(ValidationError):
    pass

class ControllerNotInitialized(ValidationError):
    pass



class EmptyScheduleException(ValidationError):
    pass

class ScheduleContinuousException(ValidationError):
    pass

class DuplicateImageName(ValidationError):
    pass

class EmptyImageListMovesName(ValidationError):
    pass

class DuplicateImageNumber(ValidationError):
    pass

