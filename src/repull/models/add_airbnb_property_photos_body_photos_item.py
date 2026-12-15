from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.add_airbnb_property_photos_body_photos_item_collection import AddAirbnbPropertyPhotosBodyPhotosItemCollection
from ..types import UNSET, Unset






T = TypeVar("T", bound="AddAirbnbPropertyPhotosBodyPhotosItem")



@_attrs_define
class AddAirbnbPropertyPhotosBodyPhotosItem:
    """ 
        Attributes:
            url (str): A public https:// image url.
            caption (str | Unset):
            collection (AddAirbnbPropertyPhotosBodyPhotosItemCollection | Unset):
     """

    url: str
    caption: str | Unset = UNSET
    collection: AddAirbnbPropertyPhotosBodyPhotosItemCollection | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        url = self.url

        caption = self.caption

        collection: str | Unset = UNSET
        if not isinstance(self.collection, Unset):
            collection = self.collection.value



        field_dict: dict[str, Any] = {}

        field_dict.update({
            "url": url,
        })
        if caption is not UNSET:
            field_dict["caption"] = caption
        if collection is not UNSET:
            field_dict["collection"] = collection

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        url = d.pop("url")

        caption = d.pop("caption", UNSET)

        _collection = d.pop("collection", UNSET)
        collection: AddAirbnbPropertyPhotosBodyPhotosItemCollection | Unset
        if isinstance(_collection,  Unset):
            collection = UNSET
        else:
            collection = AddAirbnbPropertyPhotosBodyPhotosItemCollection(_collection)




        add_airbnb_property_photos_body_photos_item = cls(
            url=url,
            caption=caption,
            collection=collection,
        )

        return add_airbnb_property_photos_body_photos_item

