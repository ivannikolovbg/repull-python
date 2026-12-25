from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.update_booking_listing_rooms_response_200_previous_item_alternative_beds_item_item import UpdateBookingListingRoomsResponse200PreviousItemAlternativeBedsItemItem
  from ..models.update_booking_listing_rooms_response_200_previous_item_beds_item import UpdateBookingListingRoomsResponse200PreviousItemBedsItem





T = TypeVar("T", bound="UpdateBookingListingRoomsResponse200PreviousItem")



@_attrs_define
class UpdateBookingListingRoomsResponse200PreviousItem:
    """ 
        Attributes:
            room_number (int | Unset): Position among the rooms of the same type, as on Airbnb. Example: 1.
            room_type (str | Unset): `bedroom`, `living_room`, or `studio` (the one room of a single-room unit type).
                Example: bedroom.
            booking_type (str | Unset):  Example: BEDROOM_SUBROOM.
            beds (list[UpdateBookingListingRoomsResponse200PreviousItemBedsItem] | Unset): The default bed setup.
            alternative_beds (list[list[UpdateBookingListingRoomsResponse200PreviousItemAlternativeBedsItemItem]] | Unset):
                Other bed setups Booking.com offers for the room. Absent when there is one.
     """

    room_number: int | Unset = UNSET
    room_type: str | Unset = UNSET
    booking_type: str | Unset = UNSET
    beds: list[UpdateBookingListingRoomsResponse200PreviousItemBedsItem] | Unset = UNSET
    alternative_beds: list[list[UpdateBookingListingRoomsResponse200PreviousItemAlternativeBedsItemItem]] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.update_booking_listing_rooms_response_200_previous_item_alternative_beds_item_item import UpdateBookingListingRoomsResponse200PreviousItemAlternativeBedsItemItem
        from ..models.update_booking_listing_rooms_response_200_previous_item_beds_item import UpdateBookingListingRoomsResponse200PreviousItemBedsItem
        room_number = self.room_number

        room_type = self.room_type

        booking_type = self.booking_type

        beds: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.beds, Unset):
            beds = []
            for beds_item_data in self.beds:
                beds_item = beds_item_data.to_dict()
                beds.append(beds_item)



        alternative_beds: list[list[dict[str, Any]]] | Unset = UNSET
        if not isinstance(self.alternative_beds, Unset):
            alternative_beds = []
            for alternative_beds_item_data in self.alternative_beds:
                alternative_beds_item = []
                for alternative_beds_item_item_data in alternative_beds_item_data:
                    alternative_beds_item_item = alternative_beds_item_item_data.to_dict()
                    alternative_beds_item.append(alternative_beds_item_item)


                alternative_beds.append(alternative_beds_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if room_number is not UNSET:
            field_dict["roomNumber"] = room_number
        if room_type is not UNSET:
            field_dict["roomType"] = room_type
        if booking_type is not UNSET:
            field_dict["bookingType"] = booking_type
        if beds is not UNSET:
            field_dict["beds"] = beds
        if alternative_beds is not UNSET:
            field_dict["alternativeBeds"] = alternative_beds

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_booking_listing_rooms_response_200_previous_item_alternative_beds_item_item import UpdateBookingListingRoomsResponse200PreviousItemAlternativeBedsItemItem
        from ..models.update_booking_listing_rooms_response_200_previous_item_beds_item import UpdateBookingListingRoomsResponse200PreviousItemBedsItem
        d = dict(src_dict)
        room_number = d.pop("roomNumber", UNSET)

        room_type = d.pop("roomType", UNSET)

        booking_type = d.pop("bookingType", UNSET)

        _beds = d.pop("beds", UNSET)
        beds: list[UpdateBookingListingRoomsResponse200PreviousItemBedsItem] | Unset = UNSET
        if _beds is not UNSET:
            beds = []
            for beds_item_data in _beds:
                beds_item = UpdateBookingListingRoomsResponse200PreviousItemBedsItem.from_dict(beds_item_data)



                beds.append(beds_item)


        _alternative_beds = d.pop("alternativeBeds", UNSET)
        alternative_beds: list[list[UpdateBookingListingRoomsResponse200PreviousItemAlternativeBedsItemItem]] | Unset = UNSET
        if _alternative_beds is not UNSET:
            alternative_beds = []
            for alternative_beds_item_data in _alternative_beds:
                alternative_beds_item = []
                _alternative_beds_item = alternative_beds_item_data
                for alternative_beds_item_item_data in (_alternative_beds_item):
                    alternative_beds_item_item = UpdateBookingListingRoomsResponse200PreviousItemAlternativeBedsItemItem.from_dict(alternative_beds_item_item_data)



                    alternative_beds_item.append(alternative_beds_item_item)

                alternative_beds.append(alternative_beds_item)


        update_booking_listing_rooms_response_200_previous_item = cls(
            room_number=room_number,
            room_type=room_type,
            booking_type=booking_type,
            beds=beds,
            alternative_beds=alternative_beds,
        )


        update_booking_listing_rooms_response_200_previous_item.additional_properties = d
        return update_booking_listing_rooms_response_200_previous_item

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
