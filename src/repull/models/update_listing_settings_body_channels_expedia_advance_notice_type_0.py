from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="UpdateListingSettingsBodyChannelsExpediaAdvanceNoticeType0")



@_attrs_define
class UpdateListingSettingsBodyChannelsExpediaAdvanceNoticeType0:
    """ How much notice a booking needs. Airbnb: its advance notice (0-24, 48, 72 or 168 hours, counted back from 11:59 PM
    on the check-in day). Booking.com: the minimum advance reservation (0-8640 hours).

        Attributes:
            hours (int):  Example: 24.
     """

    hours: int





    def to_dict(self) -> dict[str, Any]:
        hours = self.hours


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "hours": hours,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        hours = d.pop("hours")

        update_listing_settings_body_channels_expedia_advance_notice_type_0 = cls(
            hours=hours,
        )

        return update_listing_settings_body_channels_expedia_advance_notice_type_0

