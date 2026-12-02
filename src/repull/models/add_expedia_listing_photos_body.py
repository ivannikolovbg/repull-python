from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.add_expedia_listing_photos_body_photos_item import AddExpediaListingPhotosBodyPhotosItem





T = TypeVar("T", bound="AddExpediaListingPhotosBody")



@_attrs_define
class AddExpediaListingPhotosBody:
    """ 
        Attributes:
            photos (list[AddExpediaListingPhotosBodyPhotosItem]):
            room_type (bool | Unset):
     """

    photos: list[AddExpediaListingPhotosBodyPhotosItem]
    room_type: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.add_expedia_listing_photos_body_photos_item import AddExpediaListingPhotosBodyPhotosItem
        photos = []
        for photos_item_data in self.photos:
            photos_item = photos_item_data.to_dict()
            photos.append(photos_item)



        room_type = self.room_type


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "photos": photos,
        })
        if room_type is not UNSET:
            field_dict["room_type"] = room_type

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.add_expedia_listing_photos_body_photos_item import AddExpediaListingPhotosBodyPhotosItem
        d = dict(src_dict)
        photos = []
        _photos = d.pop("photos")
        for photos_item_data in (_photos):
            photos_item = AddExpediaListingPhotosBodyPhotosItem.from_dict(photos_item_data)



            photos.append(photos_item)


        room_type = d.pop("room_type", UNSET)

        add_expedia_listing_photos_body = cls(
            photos=photos,
            room_type=room_type,
        )


        add_expedia_listing_photos_body.additional_properties = d
        return add_expedia_listing_photos_body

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
