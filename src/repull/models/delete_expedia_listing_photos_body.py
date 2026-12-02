from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="DeleteExpediaListingPhotosBody")



@_attrs_define
class DeleteExpediaListingPhotosBody:
    """ 
        Attributes:
            photo_ids (list[str] | Unset):
            photo_id (str | Unset):
     """

    photo_ids: list[str] | Unset = UNSET
    photo_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        photo_ids: list[str] | Unset = UNSET
        if not isinstance(self.photo_ids, Unset):
            photo_ids = self.photo_ids



        photo_id = self.photo_id


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if photo_ids is not UNSET:
            field_dict["photo_ids"] = photo_ids
        if photo_id is not UNSET:
            field_dict["photo_id"] = photo_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        photo_ids = cast(list[str], d.pop("photo_ids", UNSET))


        photo_id = d.pop("photo_id", UNSET)

        delete_expedia_listing_photos_body = cls(
            photo_ids=photo_ids,
            photo_id=photo_id,
        )


        delete_expedia_listing_photos_body.additional_properties = d
        return delete_expedia_listing_photos_body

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
