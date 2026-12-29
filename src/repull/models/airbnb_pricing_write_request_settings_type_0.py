from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="AirbnbPricingWriteRequestSettingsType0")



@_attrs_define
class AirbnbPricingWriteRequestSettingsType0:
    """ Required for `type: "standard" | "rate-plan"`. With `type: "standard"`, only the fields you send are changed (e.g.
    `{"guests_included": 2, "price_per_extra_person": 10}`); `default_pricing_rules` and `pass_through_taxes` are sent
    as the whole list. With `type: "rate-plan"`, the whole rate-plan settings object. With `type: "fees"` it is the raw
    alternative to `fees`: `{"standard_fees": [...]}` **replaces every fee** on the listing (Airbnb does not merge), so
    send the complete list. Prefer `fees`.

     """

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        
        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        airbnb_pricing_write_request_settings_type_0 = cls(
        )


        airbnb_pricing_write_request_settings_type_0.additional_properties = d
        return airbnb_pricing_write_request_settings_type_0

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
