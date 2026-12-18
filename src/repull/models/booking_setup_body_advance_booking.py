from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="BookingSetupBodyAdvanceBooking")



@_attrs_define
class BookingSetupBodyAdvanceBooking:
    """ `create-property`: how far ahead guests can book on Booking.com, saved on the listing
    (`policies.booking.advanceBooking`) and sent once the rate plan exists. `min_hours` 0–8640, `max_days` 1–360.
    `advanceBooking` (with `minHours` / `maxDays`) is accepted as an alias.

        Attributes:
            min_hours (int | Unset):  Example: 24.
            max_days (int | Unset):  Example: 360.
     """

    min_hours: int | Unset = UNSET
    max_days: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        min_hours = self.min_hours

        max_days = self.max_days


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if min_hours is not UNSET:
            field_dict["min_hours"] = min_hours
        if max_days is not UNSET:
            field_dict["max_days"] = max_days

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        min_hours = d.pop("min_hours", UNSET)

        max_days = d.pop("max_days", UNSET)

        booking_setup_body_advance_booking = cls(
            min_hours=min_hours,
            max_days=max_days,
        )


        booking_setup_body_advance_booking.additional_properties = d
        return booking_setup_body_advance_booking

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
