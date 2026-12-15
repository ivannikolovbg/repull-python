from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.update_airbnb_property_photo_body_collection import UpdateAirbnbPropertyPhotoBodyCollection
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="UpdateAirbnbPropertyPhotoBody")



@_attrs_define
class UpdateAirbnbPropertyPhotoBody:
    """ 
        Attributes:
            photo_id (str): `photoId` from `GET /photos`.
            caption (None | str | Unset):
            collection (UpdateAirbnbPropertyPhotoBodyCollection | Unset):
            position (int | Unset):
     """

    photo_id: str
    caption: None | str | Unset = UNSET
    collection: UpdateAirbnbPropertyPhotoBodyCollection | Unset = UNSET
    position: int | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        photo_id = self.photo_id

        caption: None | str | Unset
        if isinstance(self.caption, Unset):
            caption = UNSET
        else:
            caption = self.caption

        collection: str | Unset = UNSET
        if not isinstance(self.collection, Unset):
            collection = self.collection.value


        position = self.position


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "photo_id": photo_id,
        })
        if caption is not UNSET:
            field_dict["caption"] = caption
        if collection is not UNSET:
            field_dict["collection"] = collection
        if position is not UNSET:
            field_dict["position"] = position

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        photo_id = d.pop("photo_id")

        def _parse_caption(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        caption = _parse_caption(d.pop("caption", UNSET))


        _collection = d.pop("collection", UNSET)
        collection: UpdateAirbnbPropertyPhotoBodyCollection | Unset
        if isinstance(_collection,  Unset):
            collection = UNSET
        else:
            collection = UpdateAirbnbPropertyPhotoBodyCollection(_collection)




        position = d.pop("position", UNSET)

        update_airbnb_property_photo_body = cls(
            photo_id=photo_id,
            caption=caption,
            collection=collection,
            position=position,
        )

        return update_airbnb_property_photo_body

