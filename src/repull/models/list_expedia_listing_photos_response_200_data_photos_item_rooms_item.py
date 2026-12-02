from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="ListExpediaListingPhotosResponse200DataPhotosItemRoomsItem")



@_attrs_define
class ListExpediaListingPhotosResponse200DataPhotosItemRoomsItem:
    """ 
        Attributes:
            room_content_id (str | Unset):
            room_type_id (None | str | Unset):
            room_cover (bool | Unset):
     """

    room_content_id: str | Unset = UNSET
    room_type_id: None | str | Unset = UNSET
    room_cover: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        room_content_id = self.room_content_id

        room_type_id: None | str | Unset
        if isinstance(self.room_type_id, Unset):
            room_type_id = UNSET
        else:
            room_type_id = self.room_type_id

        room_cover = self.room_cover


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if room_content_id is not UNSET:
            field_dict["roomContentId"] = room_content_id
        if room_type_id is not UNSET:
            field_dict["roomTypeId"] = room_type_id
        if room_cover is not UNSET:
            field_dict["roomCover"] = room_cover

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        room_content_id = d.pop("roomContentId", UNSET)

        def _parse_room_type_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        room_type_id = _parse_room_type_id(d.pop("roomTypeId", UNSET))


        room_cover = d.pop("roomCover", UNSET)

        list_expedia_listing_photos_response_200_data_photos_item_rooms_item = cls(
            room_content_id=room_content_id,
            room_type_id=room_type_id,
            room_cover=room_cover,
        )


        list_expedia_listing_photos_response_200_data_photos_item_rooms_item.additional_properties = d
        return list_expedia_listing_photos_response_200_data_photos_item_rooms_item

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
