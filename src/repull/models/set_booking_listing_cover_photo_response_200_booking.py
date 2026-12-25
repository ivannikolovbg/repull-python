from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="SetBookingListingCoverPhotoResponse200Booking")



@_attrs_define
class SetBookingListingCoverPhotoResponse200Booking:
    """ Which Booking.com property and room the call acted on.

        Attributes:
            listing_id (str | Unset):  Example: 30084.
            hotel_id (str | Unset):  Example: 17319836.
            room_id (None | str | Unset): The Booking.com room the listing is mapped to. Null for a listing mapped to the
                property as a whole. Example: 1731983601.
            other_hotel_ids (list[str] | Unset): Other Booking.com properties this listing is published under (pass one as
                `?hotel_id=`).
     """

    listing_id: str | Unset = UNSET
    hotel_id: str | Unset = UNSET
    room_id: None | str | Unset = UNSET
    other_hotel_ids: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        listing_id = self.listing_id

        hotel_id = self.hotel_id

        room_id: None | str | Unset
        if isinstance(self.room_id, Unset):
            room_id = UNSET
        else:
            room_id = self.room_id

        other_hotel_ids: list[str] | Unset = UNSET
        if not isinstance(self.other_hotel_ids, Unset):
            other_hotel_ids = self.other_hotel_ids




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if listing_id is not UNSET:
            field_dict["listingId"] = listing_id
        if hotel_id is not UNSET:
            field_dict["hotelId"] = hotel_id
        if room_id is not UNSET:
            field_dict["roomId"] = room_id
        if other_hotel_ids is not UNSET:
            field_dict["otherHotelIds"] = other_hotel_ids

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        listing_id = d.pop("listingId", UNSET)

        hotel_id = d.pop("hotelId", UNSET)

        def _parse_room_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        room_id = _parse_room_id(d.pop("roomId", UNSET))


        other_hotel_ids = cast(list[str], d.pop("otherHotelIds", UNSET))


        set_booking_listing_cover_photo_response_200_booking = cls(
            listing_id=listing_id,
            hotel_id=hotel_id,
            room_id=room_id,
            other_hotel_ids=other_hotel_ids,
        )


        set_booking_listing_cover_photo_response_200_booking.additional_properties = d
        return set_booking_listing_cover_photo_response_200_booking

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
