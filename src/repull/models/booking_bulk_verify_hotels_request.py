from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="BookingBulkVerifyHotelsRequest")



@_attrs_define
class BookingBulkVerifyHotelsRequest:
    """ Bulk body for `POST /v1/connect/booking/verify`, sent with an API key: claim several Booking.com properties for the
    key's workspace in one call. Do not send `sessionId` or `hotelId` with it.

        Attributes:
            hotel_ids (list[str]): Booking.com Hotel IDs (6 or more digits), up to 25 per call. Duplicates are claimed once.
                Example: ['1234567', '7654321'].
     """

    hotel_ids: list[str]





    def to_dict(self) -> dict[str, Any]:
        hotel_ids = self.hotel_ids




        field_dict: dict[str, Any] = {}

        field_dict.update({
            "hotelIds": hotel_ids,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        hotel_ids = cast(list[str], d.pop("hotelIds"))


        booking_bulk_verify_hotels_request = cls(
            hotel_ids=hotel_ids,
        )

        return booking_bulk_verify_hotels_request

