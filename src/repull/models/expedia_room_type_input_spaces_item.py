from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.expedia_room_type_input_spaces_item_beds_item import ExpediaRoomTypeInputSpacesItemBedsItem





T = TypeVar("T", bound="ExpediaRoomTypeInputSpacesItem")



@_attrs_define
class ExpediaRoomTypeInputSpacesItem:
    """ 
        Attributes:
            space (str): `Bedroom` or `LivingRoom`. Example: Bedroom.
            beds (list[ExpediaRoomTypeInputSpacesItemBedsItem]):
            number (int | Unset):  Default: 1.
     """

    space: str
    beds: list[ExpediaRoomTypeInputSpacesItemBedsItem]
    number: int | Unset = 1
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.expedia_room_type_input_spaces_item_beds_item import ExpediaRoomTypeInputSpacesItemBedsItem
        space = self.space

        beds = []
        for beds_item_data in self.beds:
            beds_item = beds_item_data.to_dict()
            beds.append(beds_item)



        number = self.number


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "space": space,
            "beds": beds,
        })
        if number is not UNSET:
            field_dict["number"] = number

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.expedia_room_type_input_spaces_item_beds_item import ExpediaRoomTypeInputSpacesItemBedsItem
        d = dict(src_dict)
        space = d.pop("space")

        beds = []
        _beds = d.pop("beds")
        for beds_item_data in (_beds):
            beds_item = ExpediaRoomTypeInputSpacesItemBedsItem.from_dict(beds_item_data)



            beds.append(beds_item)


        number = d.pop("number", UNSET)

        expedia_room_type_input_spaces_item = cls(
            space=space,
            beds=beds,
            number=number,
        )


        expedia_room_type_input_spaces_item.additional_properties = d
        return expedia_room_type_input_spaces_item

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
