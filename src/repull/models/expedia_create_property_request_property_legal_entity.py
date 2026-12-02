from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.expedia_create_property_request_property_legal_entity_type import ExpediaCreatePropertyRequestPropertyLegalEntityType






T = TypeVar("T", bound="ExpediaCreatePropertyRequestPropertyLegalEntity")



@_attrs_define
class ExpediaCreatePropertyRequestPropertyLegalEntity:
    """ Who signs Expedia's contract.

        Attributes:
            name (str):
            type_ (ExpediaCreatePropertyRequestPropertyLegalEntityType):
     """

    name: str
    type_: ExpediaCreatePropertyRequestPropertyLegalEntityType
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        name = self.name

        type_ = self.type_.value


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "name": name,
            "type": type_,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        type_ = ExpediaCreatePropertyRequestPropertyLegalEntityType(d.pop("type"))




        expedia_create_property_request_property_legal_entity = cls(
            name=name,
            type_=type_,
        )


        expedia_create_property_request_property_legal_entity.additional_properties = d
        return expedia_create_property_request_property_legal_entity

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
