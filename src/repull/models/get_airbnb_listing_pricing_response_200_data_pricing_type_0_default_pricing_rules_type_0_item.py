from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="GetAirbnbListingPricingResponse200DataPricingType0DefaultPricingRulesType0Item")



@_attrs_define
class GetAirbnbListingPricingResponse200DataPricingType0DefaultPricingRulesType0Item:
    """ 
        Attributes:
            rule_type (str | Unset): `STAYED_AT_LEAST_X_DAYS` (length of stay), `BOOKED_WITHIN_AT_MOST_X_DAYS` (last
                minute), `BOOKED_BEYOND_AT_LEAST_X_DAYS` (early bird). Example: STAYED_AT_LEAST_X_DAYS.
            price_change (float | Unset): Negative = discount. Example: -15.
            threshold_one (int | Unset): Nights (length of stay) or days before check-in. Example: 7.
            price_change_type (str | Unset):  Example: PERCENT.
     """

    rule_type: str | Unset = UNSET
    price_change: float | Unset = UNSET
    threshold_one: int | Unset = UNSET
    price_change_type: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        rule_type = self.rule_type

        price_change = self.price_change

        threshold_one = self.threshold_one

        price_change_type = self.price_change_type


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if rule_type is not UNSET:
            field_dict["ruleType"] = rule_type
        if price_change is not UNSET:
            field_dict["priceChange"] = price_change
        if threshold_one is not UNSET:
            field_dict["thresholdOne"] = threshold_one
        if price_change_type is not UNSET:
            field_dict["priceChangeType"] = price_change_type

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        rule_type = d.pop("ruleType", UNSET)

        price_change = d.pop("priceChange", UNSET)

        threshold_one = d.pop("thresholdOne", UNSET)

        price_change_type = d.pop("priceChangeType", UNSET)

        get_airbnb_listing_pricing_response_200_data_pricing_type_0_default_pricing_rules_type_0_item = cls(
            rule_type=rule_type,
            price_change=price_change,
            threshold_one=threshold_one,
            price_change_type=price_change_type,
        )


        get_airbnb_listing_pricing_response_200_data_pricing_type_0_default_pricing_rules_type_0_item.additional_properties = d
        return get_airbnb_listing_pricing_response_200_data_pricing_type_0_default_pricing_rules_type_0_item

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
