from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="UpdateListingSettingsBodyChannelsBookingPreparationTimeType0")



@_attrs_define
class UpdateListingSettingsBodyChannelsBookingPreparationTimeType0:
    """ Airbnb only: nights blocked between two stays (0, 1 or 2).

        Attributes:
            nights (int):
     """

    nights: int





    def to_dict(self) -> dict[str, Any]:
        nights = self.nights


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "nights": nights,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        nights = d.pop("nights")

        update_listing_settings_body_channels_booking_preparation_time_type_0 = cls(
            nights=nights,
        )

        return update_listing_settings_body_channels_booking_preparation_time_type_0

