from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="UpdateListingSettingsBodyChannelsExpediaInstantBookType0")



@_attrs_define
class UpdateListingSettingsBodyChannelsExpediaInstantBookType0:
    """ Airbnb only. `true` turns Instant Book on for every guest, `false` makes the listing request-to-book. To limit
    Instant Book to guests with a good track record, use `PUT /v1/channels/airbnb/listings/{id}/booking-settings`. Every
    Booking.com booking is instant.

        Attributes:
            enabled (bool):
     """

    enabled: bool





    def to_dict(self) -> dict[str, Any]:
        enabled = self.enabled


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "enabled": enabled,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        enabled = d.pop("enabled")

        update_listing_settings_body_channels_expedia_instant_book_type_0 = cls(
            enabled=enabled,
        )

        return update_listing_settings_body_channels_expedia_instant_book_type_0

