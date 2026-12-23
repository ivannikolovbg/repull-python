from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="UpdateExpediaListingPhotoBody")



@_attrs_define
class UpdateExpediaListingPhotoBody:
    """ 
        Attributes:
            photo_id (str):
            caption (str | Unset):
            label (None | str | Unset):
            room_type_ids (list[str] | Unset):
            room_cover (bool | Unset):
     """

    photo_id: str
    caption: str | Unset = UNSET
    label: None | str | Unset = UNSET
    room_type_ids: list[str] | Unset = UNSET
    room_cover: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        photo_id = self.photo_id

        caption = self.caption

        label: None | str | Unset
        if isinstance(self.label, Unset):
            label = UNSET
        else:
            label = self.label

        room_type_ids: list[str] | Unset = UNSET
        if not isinstance(self.room_type_ids, Unset):
            room_type_ids = self.room_type_ids



        room_cover = self.room_cover


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "photo_id": photo_id,
        })
        if caption is not UNSET:
            field_dict["caption"] = caption
        if label is not UNSET:
            field_dict["label"] = label
        if room_type_ids is not UNSET:
            field_dict["room_type_ids"] = room_type_ids
        if room_cover is not UNSET:
            field_dict["room_cover"] = room_cover

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        photo_id = d.pop("photo_id")

        caption = d.pop("caption", UNSET)

        def _parse_label(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        label = _parse_label(d.pop("label", UNSET))


        room_type_ids = cast(list[str], d.pop("room_type_ids", UNSET))


        room_cover = d.pop("room_cover", UNSET)

        update_expedia_listing_photo_body = cls(
            photo_id=photo_id,
            caption=caption,
            label=label,
            room_type_ids=room_type_ids,
            room_cover=room_cover,
        )


        update_expedia_listing_photo_body.additional_properties = d
        return update_expedia_listing_photo_body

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
