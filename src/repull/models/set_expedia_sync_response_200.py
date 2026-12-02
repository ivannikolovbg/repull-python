from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="SetExpediaSyncResponse200")



@_attrs_define
class SetExpediaSyncResponse200:
    """ 
        Attributes:
            property_id (str | Unset):
            sync_enabled (bool | Unset):
     """

    property_id: str | Unset = UNSET
    sync_enabled: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        property_id = self.property_id

        sync_enabled = self.sync_enabled


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if property_id is not UNSET:
            field_dict["propertyId"] = property_id
        if sync_enabled is not UNSET:
            field_dict["syncEnabled"] = sync_enabled

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        property_id = d.pop("propertyId", UNSET)

        sync_enabled = d.pop("syncEnabled", UNSET)

        set_expedia_sync_response_200 = cls(
            property_id=property_id,
            sync_enabled=sync_enabled,
        )


        set_expedia_sync_response_200.additional_properties = d
        return set_expedia_sync_response_200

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
