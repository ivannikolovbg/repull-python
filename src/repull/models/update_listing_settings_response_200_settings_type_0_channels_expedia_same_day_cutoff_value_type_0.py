from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.update_listing_settings_response_200_settings_type_0_channels_expedia_same_day_cutoff_value_type_0_day import UpdateListingSettingsResponse200SettingsType0ChannelsExpediaSameDayCutoffValueType0Day
from ..types import UNSET, Unset






T = TypeVar("T", bound="UpdateListingSettingsResponse200SettingsType0ChannelsExpediaSameDayCutoffValueType0")



@_attrs_define
class UpdateListingSettingsResponse200SettingsType0ChannelsExpediaSameDayCutoffValueType0:
    """ 
        Attributes:
            time (str | Unset):  Example: 20:00.
            day (UpdateListingSettingsResponse200SettingsType0ChannelsExpediaSameDayCutoffValueType0Day | Unset):
     """

    time: str | Unset = UNSET
    day: UpdateListingSettingsResponse200SettingsType0ChannelsExpediaSameDayCutoffValueType0Day | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        time = self.time

        day: str | Unset = UNSET
        if not isinstance(self.day, Unset):
            day = self.day.value



        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if time is not UNSET:
            field_dict["time"] = time
        if day is not UNSET:
            field_dict["day"] = day

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        time = d.pop("time", UNSET)

        _day = d.pop("day", UNSET)
        day: UpdateListingSettingsResponse200SettingsType0ChannelsExpediaSameDayCutoffValueType0Day | Unset
        if isinstance(_day,  Unset):
            day = UNSET
        else:
            day = UpdateListingSettingsResponse200SettingsType0ChannelsExpediaSameDayCutoffValueType0Day(_day)




        update_listing_settings_response_200_settings_type_0_channels_expedia_same_day_cutoff_value_type_0 = cls(
            time=time,
            day=day,
        )


        update_listing_settings_response_200_settings_type_0_channels_expedia_same_day_cutoff_value_type_0.additional_properties = d
        return update_listing_settings_response_200_settings_type_0_channels_expedia_same_day_cutoff_value_type_0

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
