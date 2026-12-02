from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.expedia_create_property_request_property import ExpediaCreatePropertyRequestProperty





T = TypeVar("T", bound="ExpediaCreatePropertyRequest")



@_attrs_define
class ExpediaCreatePropertyRequest:
    """ 
        Attributes:
            property_ (ExpediaCreatePropertyRequestProperty):
            connection_id (str | Unset): The Expedia connection to create it under. Optional when the workspace has one.
                Example: expedia:12.
     """

    property_: ExpediaCreatePropertyRequestProperty
    connection_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.expedia_create_property_request_property import ExpediaCreatePropertyRequestProperty
        property_ = self.property_.to_dict()

        connection_id = self.connection_id


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "property": property_,
        })
        if connection_id is not UNSET:
            field_dict["connectionId"] = connection_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.expedia_create_property_request_property import ExpediaCreatePropertyRequestProperty
        d = dict(src_dict)
        property_ = ExpediaCreatePropertyRequestProperty.from_dict(d.pop("property"))




        connection_id = d.pop("connectionId", UNSET)

        expedia_create_property_request = cls(
            property_=property_,
            connection_id=connection_id,
        )


        expedia_create_property_request.additional_properties = d
        return expedia_create_property_request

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
