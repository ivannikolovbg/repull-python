from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.update_booking_listing_rooms_body_rooms_item_room_type import UpdateBookingListingRoomsBodyRoomsItemRoomType
from typing import cast

if TYPE_CHECKING:
  from ..models.update_booking_listing_rooms_body_rooms_item_beds_item import UpdateBookingListingRoomsBodyRoomsItemBedsItem





T = TypeVar("T", bound="UpdateBookingListingRoomsBodyRoomsItem")



@_attrs_define
class UpdateBookingListingRoomsBodyRoomsItem:
    """ 
        Attributes:
            room_type (UpdateBookingListingRoomsBodyRoomsItemRoomType): `studio` is the one room of a single-room unit type
                (a Studio, a Double Room …): send it alone. Booking.com keeps bathrooms apart (`bathrooms` on `PATCH
                /v1/channels/booking/properties/{id}/rooms/{roomId}`).
            beds (list[UpdateBookingListingRoomsBodyRoomsItemBedsItem]): Each bed type once, with its quantity. A bedroom
                and a studio need at least one bed; a living room may have none.
     """

    room_type: UpdateBookingListingRoomsBodyRoomsItemRoomType
    beds: list[UpdateBookingListingRoomsBodyRoomsItemBedsItem]





    def to_dict(self) -> dict[str, Any]:
        from ..models.update_booking_listing_rooms_body_rooms_item_beds_item import UpdateBookingListingRoomsBodyRoomsItemBedsItem
        room_type = self.room_type.value

        beds = []
        for beds_item_data in self.beds:
            beds_item = beds_item_data.to_dict()
            beds.append(beds_item)




        field_dict: dict[str, Any] = {}

        field_dict.update({
            "room_type": room_type,
            "beds": beds,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_booking_listing_rooms_body_rooms_item_beds_item import UpdateBookingListingRoomsBodyRoomsItemBedsItem
        d = dict(src_dict)
        room_type = UpdateBookingListingRoomsBodyRoomsItemRoomType(d.pop("room_type"))




        beds = []
        _beds = d.pop("beds")
        for beds_item_data in (_beds):
            beds_item = UpdateBookingListingRoomsBodyRoomsItemBedsItem.from_dict(beds_item_data)



            beds.append(beds_item)


        update_booking_listing_rooms_body_rooms_item = cls(
            room_type=room_type,
            beds=beds,
        )

        return update_booking_listing_rooms_body_rooms_item

