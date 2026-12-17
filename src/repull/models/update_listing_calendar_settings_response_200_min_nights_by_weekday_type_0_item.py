from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="UpdateListingCalendarSettingsResponse200MinNightsByWeekdayType0Item")



@_attrs_define
class UpdateListingCalendarSettingsResponse200MinNightsByWeekdayType0Item:
    """ 
        Attributes:
            day (int | Unset): 0 = Sunday … 6 = Saturday.
            min_nights (int | Unset):
     """

    day: int | Unset = UNSET
    min_nights: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        day = self.day

        min_nights = self.min_nights


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if day is not UNSET:
            field_dict["day"] = day
        if min_nights is not UNSET:
            field_dict["minNights"] = min_nights

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        day = d.pop("day", UNSET)

        min_nights = d.pop("minNights", UNSET)

        update_listing_calendar_settings_response_200_min_nights_by_weekday_type_0_item = cls(
            day=day,
            min_nights=min_nights,
        )


        update_listing_calendar_settings_response_200_min_nights_by_weekday_type_0_item.additional_properties = d
        return update_listing_calendar_settings_response_200_min_nights_by_weekday_type_0_item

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
