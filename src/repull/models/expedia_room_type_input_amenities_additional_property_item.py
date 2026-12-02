from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="ExpediaRoomTypeInputAmenitiesAdditionalPropertyItem")



@_attrs_define
class ExpediaRoomTypeInputAmenitiesAdditionalPropertyItem:
    """ 
        Attributes:
            element_id (str | Unset):
            value (str | Unset):
     """

    element_id: str | Unset = UNSET
    value: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        element_id = self.element_id

        value = self.value


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if element_id is not UNSET:
            field_dict["elementId"] = element_id
        if value is not UNSET:
            field_dict["value"] = value

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        element_id = d.pop("elementId", UNSET)

        value = d.pop("value", UNSET)

        expedia_room_type_input_amenities_additional_property_item = cls(
            element_id=element_id,
            value=value,
        )


        expedia_room_type_input_amenities_additional_property_item.additional_properties = d
        return expedia_room_type_input_amenities_additional_property_item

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
