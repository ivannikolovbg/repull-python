from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="ExpediaPropertyListItemRoomTypesItem")



@_attrs_define
class ExpediaPropertyListItemRoomTypesItem:
    """ 
        Attributes:
            room_type_id (str):  Example: 800000001.
            name (None | str):  Example: Studio.
            units (int | None): Partner Central's count for the room type, else the listings mapped as its units. `null`
                only when neither is known. Example: 1.
     """

    room_type_id: str
    name: None | str
    units: int | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        room_type_id = self.room_type_id

        name: None | str
        name = self.name

        units: int | None
        units = self.units


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "roomTypeId": room_type_id,
            "name": name,
            "units": units,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        room_type_id = d.pop("roomTypeId")

        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))


        def _parse_units(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        units = _parse_units(d.pop("units"))


        expedia_property_list_item_room_types_item = cls(
            room_type_id=room_type_id,
            name=name,
            units=units,
        )


        expedia_property_list_item_room_types_item.additional_properties = d
        return expedia_property_list_item_room_types_item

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
