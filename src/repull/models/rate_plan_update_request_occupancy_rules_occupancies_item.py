from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="RatePlanUpdateRequestOccupancyRulesOccupanciesItem")



@_attrs_define
class RatePlanUpdateRequestOccupancyRulesOccupanciesItem:
    """ 
        Attributes:
            persons (int):
            additional (float | Unset): Signed amount added to the full-occupancy price, in the rate plan's currency (`-10`
                = 10 less).
            percentage (float | Unset): Signed percent change (`-10` = 10% less). Send `additional` or `percentage`, not
                both.
            round_ (bool | Unset):
     """

    persons: int
    additional: float | Unset = UNSET
    percentage: float | Unset = UNSET
    round_: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        persons = self.persons

        additional = self.additional

        percentage = self.percentage

        round_ = self.round_


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "persons": persons,
        })
        if additional is not UNSET:
            field_dict["additional"] = additional
        if percentage is not UNSET:
            field_dict["percentage"] = percentage
        if round_ is not UNSET:
            field_dict["round"] = round_

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        persons = d.pop("persons")

        additional = d.pop("additional", UNSET)

        percentage = d.pop("percentage", UNSET)

        round_ = d.pop("round", UNSET)

        rate_plan_update_request_occupancy_rules_occupancies_item = cls(
            persons=persons,
            additional=additional,
            percentage=percentage,
            round_=round_,
        )


        rate_plan_update_request_occupancy_rules_occupancies_item.additional_properties = d
        return rate_plan_update_request_occupancy_rules_occupancies_item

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
