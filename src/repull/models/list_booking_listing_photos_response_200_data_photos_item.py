from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="ListBookingListingPhotosResponse200DataPhotosItem")



@_attrs_define
class ListBookingListingPhotosResponse200DataPhotosItem:
    """ 
        Attributes:
            id (str | Unset): Booking.com photo id — what every photo write takes. Example: Wm8dY1cJt0s.
            url (None | str | Unset):
            width (int | None | Unset):
            height (int | None | Unset):
            quality (None | str | Unset):  Example: high.
            tag_ids (list[str] | Unset): Booking.com tag ids on the photo (names in `tags`).
            cover (bool | Unset): The property's main photo.
            rank (int | None | Unset): Position in the property gallery, 1 = first. Null when the photo is not in the
                gallery.
            in_room_gallery (bool | Unset): In the gallery of the Booking.com room this listing is mapped to.
            room_ids (list[str] | Unset): Every room of the property whose gallery has the photo.
     """

    id: str | Unset = UNSET
    url: None | str | Unset = UNSET
    width: int | None | Unset = UNSET
    height: int | None | Unset = UNSET
    quality: None | str | Unset = UNSET
    tag_ids: list[str] | Unset = UNSET
    cover: bool | Unset = UNSET
    rank: int | None | Unset = UNSET
    in_room_gallery: bool | Unset = UNSET
    room_ids: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        url: None | str | Unset
        if isinstance(self.url, Unset):
            url = UNSET
        else:
            url = self.url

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

        quality: None | str | Unset
        if isinstance(self.quality, Unset):
            quality = UNSET
        else:
            quality = self.quality

        tag_ids: list[str] | Unset = UNSET
        if not isinstance(self.tag_ids, Unset):
            tag_ids = self.tag_ids



        cover = self.cover

        rank: int | None | Unset
        if isinstance(self.rank, Unset):
            rank = UNSET
        else:
            rank = self.rank

        in_room_gallery = self.in_room_gallery

        room_ids: list[str] | Unset = UNSET
        if not isinstance(self.room_ids, Unset):
            room_ids = self.room_ids




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if url is not UNSET:
            field_dict["url"] = url
        if width is not UNSET:
            field_dict["width"] = width
        if height is not UNSET:
            field_dict["height"] = height
        if quality is not UNSET:
            field_dict["quality"] = quality
        if tag_ids is not UNSET:
            field_dict["tagIds"] = tag_ids
        if cover is not UNSET:
            field_dict["cover"] = cover
        if rank is not UNSET:
            field_dict["rank"] = rank
        if in_room_gallery is not UNSET:
            field_dict["inRoomGallery"] = in_room_gallery
        if room_ids is not UNSET:
            field_dict["roomIds"] = room_ids

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        def _parse_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        url = _parse_url(d.pop("url", UNSET))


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


        def _parse_quality(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        quality = _parse_quality(d.pop("quality", UNSET))


        tag_ids = cast(list[str], d.pop("tagIds", UNSET))


        cover = d.pop("cover", UNSET)

        def _parse_rank(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        rank = _parse_rank(d.pop("rank", UNSET))


        in_room_gallery = d.pop("inRoomGallery", UNSET)

        room_ids = cast(list[str], d.pop("roomIds", UNSET))


        list_booking_listing_photos_response_200_data_photos_item = cls(
            id=id,
            url=url,
            width=width,
            height=height,
            quality=quality,
            tag_ids=tag_ids,
            cover=cover,
            rank=rank,
            in_room_gallery=in_room_gallery,
            room_ids=room_ids,
        )


        list_booking_listing_photos_response_200_data_photos_item.additional_properties = d
        return list_booking_listing_photos_response_200_data_photos_item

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
