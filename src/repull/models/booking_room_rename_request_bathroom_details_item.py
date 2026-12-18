from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.booking_room_rename_request_bathroom_details_item_location_type_1 import BookingRoomRenameRequestBathroomDetailsItemLocationType1
from ..models.booking_room_rename_request_bathroom_details_item_location_type_2_type_1 import BookingRoomRenameRequestBathroomDetailsItemLocationType2Type1
from ..models.booking_room_rename_request_bathroom_details_item_location_type_3_type_1 import BookingRoomRenameRequestBathroomDetailsItemLocationType3Type1
from ..models.booking_room_rename_request_bathroom_details_item_type import BookingRoomRenameRequestBathroomDetailsItemType
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="BookingRoomRenameRequestBathroomDetailsItem")



@_attrs_define
class BookingRoomRenameRequestBathroomDetailsItem:
    """ 
        Attributes:
            type_ (BookingRoomRenameRequestBathroomDetailsItemType):
            location (BookingRoomRenameRequestBathroomDetailsItemLocationType1 |
                BookingRoomRenameRequestBathroomDetailsItemLocationType2Type1 |
                BookingRoomRenameRequestBathroomDetailsItemLocationType3Type1 | None | Unset): Optional. A shared bathroom
                cannot be `ensuite`. Booking.com allows some locations only for some room types and says so when it refuses one.
     """

    type_: BookingRoomRenameRequestBathroomDetailsItemType
    location: BookingRoomRenameRequestBathroomDetailsItemLocationType1 | BookingRoomRenameRequestBathroomDetailsItemLocationType2Type1 | BookingRoomRenameRequestBathroomDetailsItemLocationType3Type1 | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_.value

        location: None | str | Unset
        if isinstance(self.location, Unset):
            location = UNSET
        elif isinstance(self.location, BookingRoomRenameRequestBathroomDetailsItemLocationType1):
            location = self.location.value
        elif isinstance(self.location, BookingRoomRenameRequestBathroomDetailsItemLocationType2Type1):
            location = self.location.value
        elif isinstance(self.location, BookingRoomRenameRequestBathroomDetailsItemLocationType3Type1):
            location = self.location.value
        else:
            location = self.location


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "type": type_,
        })
        if location is not UNSET:
            field_dict["location"] = location

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = BookingRoomRenameRequestBathroomDetailsItemType(d.pop("type"))




        def _parse_location(data: object) -> BookingRoomRenameRequestBathroomDetailsItemLocationType1 | BookingRoomRenameRequestBathroomDetailsItemLocationType2Type1 | BookingRoomRenameRequestBathroomDetailsItemLocationType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                location_type_1 = BookingRoomRenameRequestBathroomDetailsItemLocationType1(data)



                return location_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                location_type_2_type_1 = BookingRoomRenameRequestBathroomDetailsItemLocationType2Type1(data)



                return location_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                location_type_3_type_1 = BookingRoomRenameRequestBathroomDetailsItemLocationType3Type1(data)



                return location_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BookingRoomRenameRequestBathroomDetailsItemLocationType1 | BookingRoomRenameRequestBathroomDetailsItemLocationType2Type1 | BookingRoomRenameRequestBathroomDetailsItemLocationType3Type1 | None | Unset, data)

        location = _parse_location(d.pop("location", UNSET))


        booking_room_rename_request_bathroom_details_item = cls(
            type_=type_,
            location=location,
        )


        booking_room_rename_request_bathroom_details_item.additional_properties = d
        return booking_room_rename_request_bathroom_details_item

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
