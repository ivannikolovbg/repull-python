from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.expedia_property_detail_room_types_item import ExpediaPropertyDetailRoomTypesItem
  from ..models.expedia_property_summary import ExpediaPropertySummary





T = TypeVar("T", bound="ExpediaPropertyDetail")



@_attrs_define
class ExpediaPropertyDetail:
    """ 
        Attributes:
            property_ (ExpediaPropertySummary | Unset):
            room_types (list[ExpediaPropertyDetailRoomTypesItem] | Unset):
     """

    property_: ExpediaPropertySummary | Unset = UNSET
    room_types: list[ExpediaPropertyDetailRoomTypesItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.expedia_property_detail_room_types_item import ExpediaPropertyDetailRoomTypesItem
        from ..models.expedia_property_summary import ExpediaPropertySummary
        property_: dict[str, Any] | Unset = UNSET
        if not isinstance(self.property_, Unset):
            property_ = self.property_.to_dict()

        room_types: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.room_types, Unset):
            room_types = []
            for room_types_item_data in self.room_types:
                room_types_item = room_types_item_data.to_dict()
                room_types.append(room_types_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if property_ is not UNSET:
            field_dict["property"] = property_
        if room_types is not UNSET:
            field_dict["roomTypes"] = room_types

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.expedia_property_detail_room_types_item import ExpediaPropertyDetailRoomTypesItem
        from ..models.expedia_property_summary import ExpediaPropertySummary
        d = dict(src_dict)
        _property_ = d.pop("property", UNSET)
        property_: ExpediaPropertySummary | Unset
        if isinstance(_property_,  Unset):
            property_ = UNSET
        else:
            property_ = ExpediaPropertySummary.from_dict(_property_)




        _room_types = d.pop("roomTypes", UNSET)
        room_types: list[ExpediaPropertyDetailRoomTypesItem] | Unset = UNSET
        if _room_types is not UNSET:
            room_types = []
            for room_types_item_data in _room_types:
                room_types_item = ExpediaPropertyDetailRoomTypesItem.from_dict(room_types_item_data)



                room_types.append(room_types_item)


        expedia_property_detail = cls(
            property_=property_,
            room_types=room_types,
        )


        expedia_property_detail.additional_properties = d
        return expedia_property_detail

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
