from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="ReorderBookingListingPhotosBody")



@_attrs_define
class ReorderBookingListingPhotosBody:
    """ 
        Attributes:
            photo_ids (list[str]):
            room_gallery (bool | Unset):
     """

    photo_ids: list[str]
    room_gallery: bool | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        photo_ids = self.photo_ids



        room_gallery = self.room_gallery


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "photo_ids": photo_ids,
        })
        if room_gallery is not UNSET:
            field_dict["room_gallery"] = room_gallery

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        photo_ids = cast(list[str], d.pop("photo_ids"))


        room_gallery = d.pop("room_gallery", UNSET)

        reorder_booking_listing_photos_body = cls(
            photo_ids=photo_ids,
            room_gallery=room_gallery,
        )

        return reorder_booking_listing_photos_body

