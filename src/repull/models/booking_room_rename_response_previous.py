from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="BookingRoomRenameResponsePrevious")



@_attrs_define
class BookingRoomRenameResponsePrevious:
    """ The room before the change.

        Attributes:
            room_name (None | str | Unset):  Example: Apartment.
            unit_name_id (None | str | Unset):  Example: 9.
            unit_type_id (None | str | Unset):  Example: 1.
     """

    room_name: None | str | Unset = UNSET
    unit_name_id: None | str | Unset = UNSET
    unit_type_id: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        room_name: None | str | Unset
        if isinstance(self.room_name, Unset):
            room_name = UNSET
        else:
            room_name = self.room_name

        unit_name_id: None | str | Unset
        if isinstance(self.unit_name_id, Unset):
            unit_name_id = UNSET
        else:
            unit_name_id = self.unit_name_id

        unit_type_id: None | str | Unset
        if isinstance(self.unit_type_id, Unset):
            unit_type_id = UNSET
        else:
            unit_type_id = self.unit_type_id


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if room_name is not UNSET:
            field_dict["roomName"] = room_name
        if unit_name_id is not UNSET:
            field_dict["unitNameId"] = unit_name_id
        if unit_type_id is not UNSET:
            field_dict["unitTypeId"] = unit_type_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_room_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        room_name = _parse_room_name(d.pop("roomName", UNSET))


        def _parse_unit_name_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unit_name_id = _parse_unit_name_id(d.pop("unitNameId", UNSET))


        def _parse_unit_type_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unit_type_id = _parse_unit_type_id(d.pop("unitTypeId", UNSET))


        booking_room_rename_response_previous = cls(
            room_name=room_name,
            unit_name_id=unit_name_id,
            unit_type_id=unit_type_id,
        )


        booking_room_rename_response_previous.additional_properties = d
        return booking_room_rename_response_previous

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
