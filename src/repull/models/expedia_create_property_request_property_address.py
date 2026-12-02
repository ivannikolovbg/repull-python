from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="ExpediaCreatePropertyRequestPropertyAddress")



@_attrs_define
class ExpediaCreatePropertyRequestPropertyAddress:
    """ 
        Attributes:
            line1 (str):
            city (str):
            country (str): ISO 3166-1 alpha-2, e.g. `CA`.
            province (str | Unset): State or province code, e.g. `BC`.
            postal_code (str | Unset):
     """

    line1: str
    city: str
    country: str
    province: str | Unset = UNSET
    postal_code: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        line1 = self.line1

        city = self.city

        country = self.country

        province = self.province

        postal_code = self.postal_code


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "line1": line1,
            "city": city,
            "country": country,
        })
        if province is not UNSET:
            field_dict["province"] = province
        if postal_code is not UNSET:
            field_dict["postalCode"] = postal_code

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        line1 = d.pop("line1")

        city = d.pop("city")

        country = d.pop("country")

        province = d.pop("province", UNSET)

        postal_code = d.pop("postalCode", UNSET)

        expedia_create_property_request_property_address = cls(
            line1=line1,
            city=city,
            country=country,
            province=province,
            postal_code=postal_code,
        )


        expedia_create_property_request_property_address.additional_properties = d
        return expedia_create_property_request_property_address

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
