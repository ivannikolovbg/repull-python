from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="ExpediaCreatePropertyRequestPropertyTax")



@_attrs_define
class ExpediaCreatePropertyRequestPropertyTax:
    """ 
        Attributes:
            legal_name (str):
            registered (bool): Registered for tax (VAT/GST) in the property's country.
            tax_id (str | Unset):
     """

    legal_name: str
    registered: bool
    tax_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        legal_name = self.legal_name

        registered = self.registered

        tax_id = self.tax_id


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "legalName": legal_name,
            "registered": registered,
        })
        if tax_id is not UNSET:
            field_dict["taxId"] = tax_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        legal_name = d.pop("legalName")

        registered = d.pop("registered")

        tax_id = d.pop("taxId", UNSET)

        expedia_create_property_request_property_tax = cls(
            legal_name=legal_name,
            registered=registered,
            tax_id=tax_id,
        )


        expedia_create_property_request_property_tax.additional_properties = d
        return expedia_create_property_request_property_tax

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
