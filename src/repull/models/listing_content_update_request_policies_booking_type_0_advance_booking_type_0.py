from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="ListingContentUpdateRequestPoliciesBookingType0AdvanceBookingType0")



@_attrs_define
class ListingContentUpdateRequestPoliciesBookingType0AdvanceBookingType0:
    """ How far ahead guests can book on Booking.com. `minHours`: at least this many hours before arrival (0 to 8640).
    `maxDays`: at most this many days ahead (1 to 360, Booking.com's limit). A field you leave out keeps its value;
    `null` in a field clears it; `advanceBooking: null` clears both, so Booking.com follows the listing's Airbnb
    settings again. Sent by the next `POST /v1/listings/{id}/publish/booking` and kept by every calendar push after it.
    To change it on Booking.com right away without a publish, use `PATCH /v1/listings/{id}/settings` with
    `channels.booking.advanceNotice` / `bookingWindow`: same stored value, pushed on its own.

        Attributes:
            min_hours (int | None | Unset):  Example: 24.
            max_days (int | None | Unset):  Example: 360.
     """

    min_hours: int | None | Unset = UNSET
    max_days: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        min_hours: int | None | Unset
        if isinstance(self.min_hours, Unset):
            min_hours = UNSET
        else:
            min_hours = self.min_hours

        max_days: int | None | Unset
        if isinstance(self.max_days, Unset):
            max_days = UNSET
        else:
            max_days = self.max_days


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if min_hours is not UNSET:
            field_dict["minHours"] = min_hours
        if max_days is not UNSET:
            field_dict["maxDays"] = max_days

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_min_hours(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        min_hours = _parse_min_hours(d.pop("minHours", UNSET))


        def _parse_max_days(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_days = _parse_max_days(d.pop("maxDays", UNSET))


        listing_content_update_request_policies_booking_type_0_advance_booking_type_0 = cls(
            min_hours=min_hours,
            max_days=max_days,
        )


        listing_content_update_request_policies_booking_type_0_advance_booking_type_0.additional_properties = d
        return listing_content_update_request_policies_booking_type_0_advance_booking_type_0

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
