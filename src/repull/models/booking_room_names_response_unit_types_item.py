from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="BookingRoomNamesResponseUnitTypesItem")



@_attrs_define
class BookingRoomNamesResponseUnitTypesItem:
    """ 
        Attributes:
            unit_type_id (str | Unset):  Example: 29.
            name (str | Unset):  Example: Holiday Home.
     """

    unit_type_id: str | Unset = UNSET
    name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        unit_type_id = self.unit_type_id

        name = self.name


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if unit_type_id is not UNSET:
            field_dict["unitTypeId"] = unit_type_id
        if name is not UNSET:
            field_dict["name"] = name

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        unit_type_id = d.pop("unitTypeId", UNSET)

        name = d.pop("name", UNSET)

        booking_room_names_response_unit_types_item = cls(
            unit_type_id=unit_type_id,
            name=name,
        )


        booking_room_names_response_unit_types_item.additional_properties = d
        return booking_room_names_response_unit_types_item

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
