from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="UpdateAirbnbHouseRulesResponse200Type0DataQuietHoursType0")



@_attrs_define
class UpdateAirbnbHouseRulesResponse200Type0DataQuietHoursType0:
    """ One quiet-hours window, whole hours on a 24 h clock. `null` when the listing has none.

        Attributes:
            start (str | Unset):  Example: 22:00.
            end (str | Unset):  Example: 08:00.
     """

    start: str | Unset = UNSET
    end: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        start = self.start

        end = self.end


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if start is not UNSET:
            field_dict["start"] = start
        if end is not UNSET:
            field_dict["end"] = end

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        start = d.pop("start", UNSET)

        end = d.pop("end", UNSET)

        update_airbnb_house_rules_response_200_type_0_data_quiet_hours_type_0 = cls(
            start=start,
            end=end,
        )


        update_airbnb_house_rules_response_200_type_0_data_quiet_hours_type_0.additional_properties = d
        return update_airbnb_house_rules_response_200_type_0_data_quiet_hours_type_0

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
