from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="UpdateBookingListingPhotoBody")



@_attrs_define
class UpdateBookingListingPhotoBody:
    """ `photo_id` plus at least one of `tag_ids`, `room_gallery`.

        Attributes:
            photo_id (str):
            tag_ids (list[int] | Unset):
            room_gallery (bool | Unset):
     """

    photo_id: str
    tag_ids: list[int] | Unset = UNSET
    room_gallery: bool | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        photo_id = self.photo_id

        tag_ids: list[int] | Unset = UNSET
        if not isinstance(self.tag_ids, Unset):
            tag_ids = self.tag_ids



        room_gallery = self.room_gallery


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "photo_id": photo_id,
        })
        if tag_ids is not UNSET:
            field_dict["tag_ids"] = tag_ids
        if room_gallery is not UNSET:
            field_dict["room_gallery"] = room_gallery

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        photo_id = d.pop("photo_id")

        tag_ids = cast(list[int], d.pop("tag_ids", UNSET))


        room_gallery = d.pop("room_gallery", UNSET)

        update_booking_listing_photo_body = cls(
            photo_id=photo_id,
            tag_ids=tag_ids,
            room_gallery=room_gallery,
        )

        return update_booking_listing_photo_body

