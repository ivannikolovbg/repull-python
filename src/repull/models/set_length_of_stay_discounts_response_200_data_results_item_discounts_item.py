from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="SetLengthOfStayDiscountsResponse200DataResultsItemDiscountsItem")



@_attrs_define
class SetLengthOfStayDiscountsResponse200DataResultsItemDiscountsItem:
    """ 
        Attributes:
            min_nights (int): Stays of this many nights or more get the discount. Example: 7.
            percent (int): Percent off the nightly price. Example: 10.
     """

    min_nights: int
    percent: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        min_nights = self.min_nights

        percent = self.percent


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "minNights": min_nights,
            "percent": percent,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        min_nights = d.pop("minNights")

        percent = d.pop("percent")

        set_length_of_stay_discounts_response_200_data_results_item_discounts_item = cls(
            min_nights=min_nights,
            percent=percent,
        )


        set_length_of_stay_discounts_response_200_data_results_item_discounts_item.additional_properties = d
        return set_length_of_stay_discounts_response_200_data_results_item_discounts_item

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
