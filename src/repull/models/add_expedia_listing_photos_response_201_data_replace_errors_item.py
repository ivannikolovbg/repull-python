from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="AddExpediaListingPhotosResponse201DataReplaceErrorsItem")



@_attrs_define
class AddExpediaListingPhotosResponse201DataReplaceErrorsItem:
    """ 
        Attributes:
            new_id (str):
            old_ids (list[str]):
            error (str):
     """

    new_id: str
    old_ids: list[str]
    error: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        new_id = self.new_id

        old_ids = self.old_ids



        error = self.error


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "newId": new_id,
            "oldIds": old_ids,
            "error": error,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        new_id = d.pop("newId")

        old_ids = cast(list[str], d.pop("oldIds"))


        error = d.pop("error")

        add_expedia_listing_photos_response_201_data_replace_errors_item = cls(
            new_id=new_id,
            old_ids=old_ids,
            error=error,
        )


        add_expedia_listing_photos_response_201_data_replace_errors_item.additional_properties = d
        return add_expedia_listing_photos_response_201_data_replace_errors_item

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
