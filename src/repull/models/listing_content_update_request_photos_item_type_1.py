from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.listing_content_update_request_photos_item_type_1_tags_type_0_item import ListingContentUpdateRequestPhotosItemType1TagsType0Item
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="ListingContentUpdateRequestPhotosItemType1")



@_attrs_define
class ListingContentUpdateRequestPhotosItemType1:
    """ 
        Attributes:
            url (str): Hosted image URL (http/https).
            thumbnail_url (None | str | Unset):
            caption (None | str | Unset):
            category (None | str | Unset):  Default: 'property'.
            width (int | None | Unset):
            height (int | None | Unset):
            sort_order (int | None | Unset): Explicit position; defaults to the array index.
            source_url (None | str | Unset): Provenance URL; defaults to `url`.
            room_id (None | str | Unset): A string, like every Repull id (a number is accepted too). One of the listing's
                rooms (`rooms[].id` of `GET /v1/listings/{id}?include=rooms`); `null` or omitted = no room. A room this same
                request adds has no id yet: add it first, then assign photos. An id that is not one of the listing's rooms is
                refused with `422 invalid_params` naming `photos[i].roomId`. On publish: Airbnb puts the photo in that room (the
                photo tour); Booking.com puts it in the listing's room gallery and adds the room type's tag; Expedia puts it on
                the room type. See https://repull.dev/docs/create-a-listing#photo-rooms-tags. Example: 7101.
            tags (list[ListingContentUpdateRequestPhotosItemType1TagsType0Item] | None | Unset): What the photo shows, in
                channel-neutral tags. `null` or omitted = none set (each channel keeps its own tags); `[]` = none. An unknown
                tag is refused with `422 invalid_params` naming `photos[i].tags[j]`. On publish: Booking.com gets the matching
                photo tag ids (sending `tags` replaces the photo's Booking.com tags); Expedia puts property-level tags
                (exterior, pool, view…) on the property; tiket.com picks the image category; Airbnb and Vrbo have no photo tags,
                which the publish result says in `warnings`. See https://repull.dev/docs/create-a-listing#photo-rooms-tags.
                Example: ['exterior'].
     """

    url: str
    thumbnail_url: None | str | Unset = UNSET
    caption: None | str | Unset = UNSET
    category: None | str | Unset = 'property'
    width: int | None | Unset = UNSET
    height: int | None | Unset = UNSET
    sort_order: int | None | Unset = UNSET
    source_url: None | str | Unset = UNSET
    room_id: None | str | Unset = UNSET
    tags: list[ListingContentUpdateRequestPhotosItemType1TagsType0Item] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        url = self.url

        thumbnail_url: None | str | Unset
        if isinstance(self.thumbnail_url, Unset):
            thumbnail_url = UNSET
        else:
            thumbnail_url = self.thumbnail_url

        caption: None | str | Unset
        if isinstance(self.caption, Unset):
            caption = UNSET
        else:
            caption = self.caption

        category: None | str | Unset
        if isinstance(self.category, Unset):
            category = UNSET
        else:
            category = self.category

        width: int | None | Unset
        if isinstance(self.width, Unset):
            width = UNSET
        else:
            width = self.width

        height: int | None | Unset
        if isinstance(self.height, Unset):
            height = UNSET
        else:
            height = self.height

        sort_order: int | None | Unset
        if isinstance(self.sort_order, Unset):
            sort_order = UNSET
        else:
            sort_order = self.sort_order

        source_url: None | str | Unset
        if isinstance(self.source_url, Unset):
            source_url = UNSET
        else:
            source_url = self.source_url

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


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "url": url,
        })
        if thumbnail_url is not UNSET:
            field_dict["thumbnailUrl"] = thumbnail_url
        if caption is not UNSET:
            field_dict["caption"] = caption
        if category is not UNSET:
            field_dict["category"] = category
        if width is not UNSET:
            field_dict["width"] = width
        if height is not UNSET:
            field_dict["height"] = height
        if sort_order is not UNSET:
            field_dict["sortOrder"] = sort_order
        if source_url is not UNSET:
            field_dict["sourceUrl"] = source_url
        if room_id is not UNSET:
            field_dict["roomId"] = room_id
        if tags is not UNSET:
            field_dict["tags"] = tags

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        url = d.pop("url")

        def _parse_thumbnail_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        thumbnail_url = _parse_thumbnail_url(d.pop("thumbnailUrl", UNSET))


        def _parse_caption(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        caption = _parse_caption(d.pop("caption", UNSET))


        def _parse_category(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        category = _parse_category(d.pop("category", UNSET))


        def _parse_width(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        width = _parse_width(d.pop("width", UNSET))


        def _parse_height(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        height = _parse_height(d.pop("height", UNSET))


        def _parse_sort_order(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        sort_order = _parse_sort_order(d.pop("sortOrder", UNSET))


        def _parse_source_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        source_url = _parse_source_url(d.pop("sourceUrl", UNSET))


        def _parse_room_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        room_id = _parse_room_id(d.pop("roomId", UNSET))


        def _parse_tags(data: object) -> list[ListingContentUpdateRequestPhotosItemType1TagsType0Item] | None | Unset:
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
                    tags_type_0_item = ListingContentUpdateRequestPhotosItemType1TagsType0Item(tags_type_0_item_data)



                    tags_type_0.append(tags_type_0_item)

                return tags_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ListingContentUpdateRequestPhotosItemType1TagsType0Item] | None | Unset, data)

        tags = _parse_tags(d.pop("tags", UNSET))


        listing_content_update_request_photos_item_type_1 = cls(
            url=url,
            thumbnail_url=thumbnail_url,
            caption=caption,
            category=category,
            width=width,
            height=height,
            sort_order=sort_order,
            source_url=source_url,
            room_id=room_id,
            tags=tags,
        )


        listing_content_update_request_photos_item_type_1.additional_properties = d
        return listing_content_update_request_photos_item_type_1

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
