from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="SetLengthOfStayPricesBodyRatesItemPricesItem")



@_attrs_define
class SetLengthOfStayPricesBodyRatesItemPricesItem:
    """ 
        Attributes:
            nights (int):
            total (float): The price of the whole stay, in the listing currency (up to 2 decimals). `0` closes that stay
                length.
     """

    nights: int
    total: float
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        nights = self.nights

        total = self.total


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "nights": nights,
            "total": total,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        nights = d.pop("nights")

        total = d.pop("total")

        set_length_of_stay_prices_body_rates_item_prices_item = cls(
            nights=nights,
            total=total,
        )


        set_length_of_stay_prices_body_rates_item_prices_item.additional_properties = d
        return set_length_of_stay_prices_body_rates_item_prices_item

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
