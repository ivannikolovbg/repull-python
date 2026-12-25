from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="ListBookingListingPhotosResponse200DataRoomGalleryType0")



@_attrs_define
class ListBookingListingPhotosResponse200DataRoomGalleryType0:
    """ The gallery of the room this listing is mapped to.

        Attributes:
            room_id (str | Unset):
            order (list[str] | Unset):
     """

    room_id: str | Unset = UNSET
    order: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        room_id = self.room_id

        order: list[str] | Unset = UNSET
        if not isinstance(self.order, Unset):
            order = self.order




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if room_id is not UNSET:
            field_dict["roomId"] = room_id
        if order is not UNSET:
            field_dict["order"] = order

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        room_id = d.pop("roomId", UNSET)

        order = cast(list[str], d.pop("order", UNSET))


        list_booking_listing_photos_response_200_data_room_gallery_type_0 = cls(
            room_id=room_id,
            order=order,
        )


        list_booking_listing_photos_response_200_data_room_gallery_type_0.additional_properties = d
        return list_booking_listing_photos_response_200_data_room_gallery_type_0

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
