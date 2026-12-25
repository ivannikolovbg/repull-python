from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.listing_photo_tags_type_0_item import ListingPhotoTagsType0Item
from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
import datetime






T = TypeVar("T", bound="ListingPhoto")



@_attrs_define
class ListingPhoto:
    """ 
        Attributes:
            url (str | Unset): Public URL for the photo.
            path (str | Unset): Storage path — pass to `DELETE /v1/listings/{id}/photos` to remove this photo.
            size (int | Unset): File size in bytes.
            room_id (None | str | Unset): The listing room this photo is in, when the file is one of the listing's photos
                (`PUT /v1/listings/{id}/content` `photos`); else `null`. Example: 7101.
            tags (list[ListingPhotoTagsType0Item] | None | Unset): The photo's channel-neutral tags, when the file is one of
                the listing's photos and has tags; else `null`. Example: ['exterior'].
            created_at (datetime.datetime | Unset):
     """

    url: str | Unset = UNSET
    path: str | Unset = UNSET
    size: int | Unset = UNSET
    room_id: None | str | Unset = UNSET
    tags: list[ListingPhotoTagsType0Item] | None | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        url = self.url

        path = self.path

        size = self.size

        room_id: None | str | Unset
        if isinstance(self.room_id, Unset):
            room_id = UNSET
        else:
            room_id = self.room_id

        tags: list[str] | None | Unset
        if isinstance(self.tags, Unset):
            tags = UNSET
        elif isinstance(self.tags, list):
            tags = []
            for tags_type_0_item_data in self.tags:
                tags_type_0_item = tags_type_0_item_data.value
                tags.append(tags_type_0_item)


        else:
            tags = self.tags

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if url is not UNSET:
            field_dict["url"] = url
        if path is not UNSET:
            field_dict["path"] = path
        if size is not UNSET:
            field_dict["size"] = size
        if room_id is not UNSET:
            field_dict["roomId"] = room_id
        if tags is not UNSET:
            field_dict["tags"] = tags
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        url = d.pop("url", UNSET)

        path = d.pop("path", UNSET)

        size = d.pop("size", UNSET)

        def _parse_room_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        room_id = _parse_room_id(d.pop("roomId", UNSET))


        def _parse_tags(data: object) -> list[ListingPhotoTagsType0Item] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                tags_type_0 = []
                _tags_type_0 = data
                for tags_type_0_item_data in (_tags_type_0):
                    tags_type_0_item = ListingPhotoTagsType0Item(tags_type_0_item_data)



                    tags_type_0.append(tags_type_0_item)

                return tags_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ListingPhotoTagsType0Item] | None | Unset, data)

        tags = _parse_tags(d.pop("tags", UNSET))


        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = isoparse(_created_at)




        listing_photo = cls(
            url=url,
            path=path,
            size=size,
            room_id=room_id,
            tags=tags,
            created_at=created_at,
        )


        listing_photo.additional_properties = d
        return listing_photo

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
