from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="UpdateListingCalendarSettingsBodyMinNightsByWeekdayItem")



@_attrs_define
class UpdateListingCalendarSettingsBodyMinNightsByWeekdayItem:
    """ 
        Attributes:
            day (int): 0 = Sunday … 6 = Saturday.
            min_nights (int):
     """

    day: int
    min_nights: int





    def to_dict(self) -> dict[str, Any]:
        day = self.day

        min_nights = self.min_nights


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "day": day,
            "minNights": min_nights,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        day = d.pop("day")

        min_nights = d.pop("minNights")

        update_listing_calendar_settings_body_min_nights_by_weekday_item = cls(
            day=day,
            min_nights=min_nights,
        )

        return update_listing_calendar_settings_body_min_nights_by_weekday_item

