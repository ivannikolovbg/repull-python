from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.update_booking_listing_rooms_body_rooms_item import UpdateBookingListingRoomsBodyRoomsItem





T = TypeVar("T", bound="UpdateBookingListingRoomsBody")



@_attrs_define
class UpdateBookingListingRoomsBody:
    """ 
        Attributes:
            rooms (list[UpdateBookingListingRoomsBodyRoomsItem]):
     """

    rooms: list[UpdateBookingListingRoomsBodyRoomsItem]





    def to_dict(self) -> dict[str, Any]:
        from ..models.update_booking_listing_rooms_body_rooms_item import UpdateBookingListingRoomsBodyRoomsItem
        rooms = []
        for rooms_item_data in self.rooms:
            rooms_item = rooms_item_data.to_dict()
            rooms.append(rooms_item)




        field_dict: dict[str, Any] = {}

        field_dict.update({
            "rooms": rooms,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_booking_listing_rooms_body_rooms_item import UpdateBookingListingRoomsBodyRoomsItem
        d = dict(src_dict)
        rooms = []
        _rooms = d.pop("rooms")
        for rooms_item_data in (_rooms):
            rooms_item = UpdateBookingListingRoomsBodyRoomsItem.from_dict(rooms_item_data)



            rooms.append(rooms_item)


        update_booking_listing_rooms_body = cls(
            rooms=rooms,
        )

        return update_booking_listing_rooms_body

