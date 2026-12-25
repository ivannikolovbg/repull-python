from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="UpdateListingSettingsResponse200SettingsType0ChannelsExpediaBookingWindowValueType0")



@_attrs_define
class UpdateListingSettingsResponse200SettingsType0ChannelsExpediaBookingWindowValueType0:
    """ 
        Attributes:
            days (int | None | Unset):
            unlimited (bool | Unset):
     """

    days: int | None | Unset = UNSET
    unlimited: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        days: int | None | Unset
        if isinstance(self.days, Unset):
            days = UNSET
        else:
            days = self.days

        unlimited = self.unlimited


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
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
        def _parse_days(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        days = _parse_days(d.pop("days", UNSET))


        unlimited = d.pop("unlimited", UNSET)

        update_listing_settings_response_200_settings_type_0_channels_expedia_booking_window_value_type_0 = cls(
            days=days,
            unlimited=unlimited,
        )


        update_listing_settings_response_200_settings_type_0_channels_expedia_booking_window_value_type_0.additional_properties = d
        return update_listing_settings_response_200_settings_type_0_channels_expedia_booking_window_value_type_0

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
