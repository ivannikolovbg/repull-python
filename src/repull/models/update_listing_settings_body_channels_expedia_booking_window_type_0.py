from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="UpdateListingSettingsBodyChannelsExpediaBookingWindowType0")



@_attrs_define
class UpdateListingSettingsBodyChannelsExpediaBookingWindowType0:
    """ How far ahead guests may book. Send `days`, or `unlimited: true` (Airbnb only). Airbnb: 0-1125 days. Booking.com:
    the maximum advance reservation, 1-360 days.

        Attributes:
            days (int | Unset):  Example: 365.
            unlimited (bool | Unset):
     """

    days: int | Unset = UNSET
    unlimited: bool | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        days = self.days

        unlimited = self.unlimited


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if days is not UNSET:
            field_dict["days"] = days
        if unlimited is not UNSET:
            field_dict["unlimited"] = unlimited

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        days = d.pop("days", UNSET)

        unlimited = d.pop("unlimited", UNSET)

        update_listing_settings_body_channels_expedia_booking_window_type_0 = cls(
            days=days,
            unlimited=unlimited,
        )

        return update_listing_settings_body_channels_expedia_booking_window_type_0

