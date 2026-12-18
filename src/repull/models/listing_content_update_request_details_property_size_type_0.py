from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.listing_content_update_request_details_property_size_type_0_unit import ListingContentUpdateRequestDetailsPropertySizeType0Unit






T = TypeVar("T", bound="ListingContentUpdateRequestDetailsPropertySizeType0")



@_attrs_define
class ListingContentUpdateRequestDetailsPropertySizeType0:
    """ Floor area. `null` clears it.

        Attributes:
            value (float): More than 0. Example: 85.
            unit (ListingContentUpdateRequestDetailsPropertySizeType0Unit):  Example: sqm.
     """

    value: float
    unit: ListingContentUpdateRequestDetailsPropertySizeType0Unit
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        value = self.value

        unit = self.unit.value


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "value": value,
            "unit": unit,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        value = d.pop("value")

        unit = ListingContentUpdateRequestDetailsPropertySizeType0Unit(d.pop("unit"))




        listing_content_update_request_details_property_size_type_0 = cls(
            value=value,
            unit=unit,
        )


        listing_content_update_request_details_property_size_type_0.additional_properties = d
        return listing_content_update_request_details_property_size_type_0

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
