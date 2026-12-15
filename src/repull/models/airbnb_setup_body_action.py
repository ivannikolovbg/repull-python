from enum import Enum

class AirbnbSetupBodyAction(str, Enum):
    ACTIVATE = "activate"
    ADD_ROOM = "add-room"
    CREATE_PROPERTY = "create-property"
    DELETE_PROPERTY = "delete-property"
    LINK_LISTING = "link-listing"
    UNLINK_LISTING = "unlink-listing"

    def __str__(self) -> str:
        return str(self.value)
