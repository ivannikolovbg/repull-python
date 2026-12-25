from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="AddBookingListingPhotosBodyPhotosItem")



@_attrs_define
class AddBookingListingPhotosBodyPhotosItem:
    """ 
        Attributes:
            url (str): A hosted http(s) JPEG or PNG Booking.com can download.
            tag_ids (list[int] | Unset): Booking.com tag ids (`tags` of `GET …/photos`).
     """

    url: str
    tag_ids: list[int] | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        url = self.url

        tag_ids: list[int] | Unset = UNSET
        if not isinstance(self.tag_ids, Unset):
            tag_ids = self.tag_ids




        field_dict: dict[str, Any] = {}

        field_dict.update({
            "url": url,
        })
        if tag_ids is not UNSET:
            field_dict["tag_ids"] = tag_ids

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        url = d.pop("url")

        tag_ids = cast(list[int], d.pop("tag_ids", UNSET))


        add_booking_listing_photos_body_photos_item = cls(
            url=url,
            tag_ids=tag_ids,
        )

        return add_booking_listing_photos_body_photos_item

