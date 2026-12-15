from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.update_airbnb_property_photo_response_200_photos_item_collection import UpdateAirbnbPropertyPhotoResponse200PhotosItemCollection
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="UpdateAirbnbPropertyPhotoResponse200PhotosItem")



@_attrs_define
class UpdateAirbnbPropertyPhotoResponse200PhotosItem:
    """ 
        Attributes:
            photo_id (None | str | Unset):  Example: 2347154218.
            url (None | str | Unset):
            collection (UpdateAirbnbPropertyPhotoResponse200PhotosItemCollection | Unset): `overview`: the property page's
                main gallery — its first photo is the cover. `additional`: further photos.
            position (int | Unset): 1-based position inside its collection.
            caption (None | str | Unset):
     """

    photo_id: None | str | Unset = UNSET
    url: None | str | Unset = UNSET
    collection: UpdateAirbnbPropertyPhotoResponse200PhotosItemCollection | Unset = UNSET
    position: int | Unset = UNSET
    caption: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        photo_id: None | str | Unset
        if isinstance(self.photo_id, Unset):
            photo_id = UNSET
        else:
            photo_id = self.photo_id

        url: None | str | Unset
        if isinstance(self.url, Unset):
            url = UNSET
        else:
            url = self.url

        collection: str | Unset = UNSET
        if not isinstance(self.collection, Unset):
            collection = self.collection.value


        position = self.position

        caption: None | str | Unset
        if isinstance(self.caption, Unset):
            caption = UNSET
        else:
            caption = self.caption


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if photo_id is not UNSET:
            field_dict["photoId"] = photo_id
        if url is not UNSET:
            field_dict["url"] = url
        if collection is not UNSET:
            field_dict["collection"] = collection
        if position is not UNSET:
            field_dict["position"] = position
        if caption is not UNSET:
            field_dict["caption"] = caption

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_photo_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        photo_id = _parse_photo_id(d.pop("photoId", UNSET))


        def _parse_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        url = _parse_url(d.pop("url", UNSET))


        _collection = d.pop("collection", UNSET)
        collection: UpdateAirbnbPropertyPhotoResponse200PhotosItemCollection | Unset
        if isinstance(_collection,  Unset):
            collection = UNSET
        else:
            collection = UpdateAirbnbPropertyPhotoResponse200PhotosItemCollection(_collection)




        position = d.pop("position", UNSET)

        def _parse_caption(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        caption = _parse_caption(d.pop("caption", UNSET))


        update_airbnb_property_photo_response_200_photos_item = cls(
            photo_id=photo_id,
            url=url,
            collection=collection,
            position=position,
            caption=caption,
        )


        update_airbnb_property_photo_response_200_photos_item.additional_properties = d
        return update_airbnb_property_photo_response_200_photos_item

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
