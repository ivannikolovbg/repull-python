from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="UpdateListingSettingsBodyChannelsExpediaCheckOutType0")



@_attrs_define
class UpdateListingSettingsBodyChannelsExpediaCheckOutType0:
    """ Airbnb and Expedia: the check-out time, an hour of the day (0-23). On Expedia it is the property's check-out time,
    shared by every unit.

        Attributes:
            time (int):
     """

    time: int





    def to_dict(self) -> dict[str, Any]:
        time = self.time


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "time": time,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        time = d.pop("time")

        update_listing_settings_body_channels_expedia_check_out_type_0 = cls(
            time=time,
        )

        return update_listing_settings_body_channels_expedia_check_out_type_0

