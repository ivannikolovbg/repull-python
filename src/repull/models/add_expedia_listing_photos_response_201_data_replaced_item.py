from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="AddExpediaListingPhotosResponse201DataReplacedItem")



@_attrs_define
class AddExpediaListingPhotosResponse201DataReplacedItem:
    """ 
        Attributes:
            old_id (str):
            new_id (str):
     """

    old_id: str
    new_id: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        old_id = self.old_id

        new_id = self.new_id


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "oldId": old_id,
            "newId": new_id,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        old_id = d.pop("oldId")

        new_id = d.pop("newId")

        add_expedia_listing_photos_response_201_data_replaced_item = cls(
            old_id=old_id,
            new_id=new_id,
        )


        add_expedia_listing_photos_response_201_data_replaced_item.additional_properties = d
        return add_expedia_listing_photos_response_201_data_replaced_item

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
