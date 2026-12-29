from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="GetLengthOfStayPricesResponse200DataSendsItemRatesItemPricesItem")



@_attrs_define
class GetLengthOfStayPricesResponse200DataSendsItemRatesItemPricesItem:
    """ 
        Attributes:
            nights (int | Unset):
            total (float | Unset):
     """

    nights: int | Unset = UNSET
    total: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        nights = self.nights

        total = self.total


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if nights is not UNSET:
            field_dict["nights"] = nights
        if total is not UNSET:
            field_dict["total"] = total

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        nights = d.pop("nights", UNSET)

        total = d.pop("total", UNSET)

        get_length_of_stay_prices_response_200_data_sends_item_rates_item_prices_item = cls(
            nights=nights,
            total=total,
        )


        get_length_of_stay_prices_response_200_data_sends_item_rates_item_prices_item.additional_properties = d
        return get_length_of_stay_prices_response_200_data_sends_item_rates_item_prices_item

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
