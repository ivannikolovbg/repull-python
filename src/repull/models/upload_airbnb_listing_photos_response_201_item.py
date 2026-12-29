from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="UploadAirbnbListingPhotosResponse201Item")



@_attrs_define
class UploadAirbnbListingPhotosResponse201Item:
    """ 
        Attributes:
            id (str): The photo id: `photo_id` on `PATCH /photos`, `PUT /photos/cover` and `DELETE /photos`, an entry of
                `photo_ids` on `PUT /photos/order`, and `photoAirbnbId` on `GET /photos`. Example:
                1234567890123456789_1000000001.
            caption (None | str | Unset):
            extra_medium_url (None | str | Unset): Airbnb CDN url, medium size.
            small_url (None | str | Unset): Airbnb CDN url, small size.
            thumbnail_url (None | str | Unset): Airbnb CDN url, thumbnail size.
            sort_order (int | None | Unset): Position in the tour. Example: 40.
            category (None | str | Unset): `LISTING`, `ROOM`, `LISTING_AMENITY` or `ROOM_AMENITY`. Example: LISTING.
            media_id (str | Unset): Airbnb's media id (the part of `id` after the underscore). Example: 1000000001.
            listing_id (str | Unset): The Airbnb listing id. Example: 1234567890123456789.
            room_id (None | str | Unset): The Airbnb room the photo is filed under (`roomId` from `GET /rooms`), or null.
            existing (bool | Unset): `true` when Airbnb already had this exact image on the listing: no copy was made and
                `id` is that photo's.
            sort_order_error (str | Unset): Only when a requested `sort_order` could not be set: Airbnb's reason. The photo
                was uploaded.
     """

    id: str
    caption: None | str | Unset = UNSET
    extra_medium_url: None | str | Unset = UNSET
    small_url: None | str | Unset = UNSET
    thumbnail_url: None | str | Unset = UNSET
    sort_order: int | None | Unset = UNSET
    category: None | str | Unset = UNSET
    media_id: str | Unset = UNSET
    listing_id: str | Unset = UNSET
    room_id: None | str | Unset = UNSET
    existing: bool | Unset = UNSET
    sort_order_error: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        caption: None | str | Unset
        if isinstance(self.caption, Unset):
            caption = UNSET
        else:
            caption = self.caption

        extra_medium_url: None | str | Unset
        if isinstance(self.extra_medium_url, Unset):
            extra_medium_url = UNSET
        else:
            extra_medium_url = self.extra_medium_url

        small_url: None | str | Unset
        if isinstance(self.small_url, Unset):
            small_url = UNSET
        else:
            small_url = self.small_url

        thumbnail_url: None | str | Unset
        if isinstance(self.thumbnail_url, Unset):
            thumbnail_url = UNSET
        else:
            thumbnail_url = self.thumbnail_url

        sort_order: int | None | Unset
        if isinstance(self.sort_order, Unset):
            sort_order = UNSET
        else:
            sort_order = self.sort_order

        category: None | str | Unset
        if isinstance(self.category, Unset):
            category = UNSET
        else:
            category = self.category

        media_id = self.media_id

        listing_id = self.listing_id

        room_id: None | str | Unset
        if isinstance(self.room_id, Unset):
            room_id = UNSET
        else:
            room_id = self.room_id

        existing = self.existing

        sort_order_error = self.sort_order_error


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
        })
        if caption is not UNSET:
            field_dict["caption"] = caption
        if extra_medium_url is not UNSET:
            field_dict["extraMediumUrl"] = extra_medium_url
        if small_url is not UNSET:
            field_dict["smallUrl"] = small_url
        if thumbnail_url is not UNSET:
            field_dict["thumbnailUrl"] = thumbnail_url
        if sort_order is not UNSET:
            field_dict["sortOrder"] = sort_order
        if category is not UNSET:
            field_dict["category"] = category
        if media_id is not UNSET:
            field_dict["mediaId"] = media_id
        if listing_id is not UNSET:
            field_dict["listingId"] = listing_id
        if room_id is not UNSET:
            field_dict["roomId"] = room_id
        if existing is not UNSET:
            field_dict["existing"] = existing
        if sort_order_error is not UNSET:
            field_dict["sortOrderError"] = sort_order_error

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        def _parse_caption(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        caption = _parse_caption(d.pop("caption", UNSET))


        def _parse_extra_medium_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        extra_medium_url = _parse_extra_medium_url(d.pop("extraMediumUrl", UNSET))


        def _parse_small_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        small_url = _parse_small_url(d.pop("smallUrl", UNSET))


        def _parse_thumbnail_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        thumbnail_url = _parse_thumbnail_url(d.pop("thumbnailUrl", UNSET))


        def _parse_sort_order(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        sort_order = _parse_sort_order(d.pop("sortOrder", UNSET))


        def _parse_category(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        category = _parse_category(d.pop("category", UNSET))


        media_id = d.pop("mediaId", UNSET)

        listing_id = d.pop("listingId", UNSET)

        def _parse_room_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        room_id = _parse_room_id(d.pop("roomId", UNSET))


        existing = d.pop("existing", UNSET)

        sort_order_error = d.pop("sortOrderError", UNSET)

        upload_airbnb_listing_photos_response_201_item = cls(
            id=id,
            caption=caption,
            extra_medium_url=extra_medium_url,
            small_url=small_url,
            thumbnail_url=thumbnail_url,
            sort_order=sort_order,
            category=category,
            media_id=media_id,
            listing_id=listing_id,
            room_id=room_id,
            existing=existing,
            sort_order_error=sort_order_error,
        )


        upload_airbnb_listing_photos_response_201_item.additional_properties = d
        return upload_airbnb_listing_photos_response_201_item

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
