from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="PullListingFromBookingBody")



@_attrs_define
class PullListingFromBookingBody:
    """ Optional. Omit the body to pull the listing's Booking.com property.

        Attributes:
            hotel_id (str | Unset): The Booking.com property to pull from, when the listing is mapped under several.
                Example: 1234567.
     """

    hotel_id: str | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        hotel_id = self.hotel_id


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if hotel_id is not UNSET:
            field_dict["hotelId"] = hotel_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        hotel_id = d.pop("hotelId", UNSET)

        pull_listing_from_booking_body = cls(
            hotel_id=hotel_id,
        )

        return pull_listing_from_booking_body

