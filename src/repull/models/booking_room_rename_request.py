from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="BookingRoomRenameRequest")



@_attrs_define
class BookingRoomRenameRequest:
    """ Body of `PATCH /v1/channels/booking/properties/{id}/rooms/{roomId}`. Send `unitNameId` or `name` (or both, naming
    the same name). Any other field is refused: prices, availability and restrictions are never sent from here.

        Attributes:
            unit_name_id (int | Unset): Booking.com unit name id, from `GET …/rooms/{roomId}/names`. Example: 865.
            name (str | Unset): The exact text of a Booking.com unit name (case-insensitive), resolved to its id. Example:
                One-Bedroom Apartment.
            unit_type_id (int | Unset): Change the room's unit type too (one of `unitTypes[].unitTypeId` from `GET
                …/rooms/{roomId}/names`). Needs a name of that type. The room's beds and sub-rooms stay as they are. Example:
                29.
     """

    unit_name_id: int | Unset = UNSET
    name: str | Unset = UNSET
    unit_type_id: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        unit_name_id = self.unit_name_id

        name = self.name

        unit_type_id = self.unit_type_id


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if unit_name_id is not UNSET:
            field_dict["unitNameId"] = unit_name_id
        if name is not UNSET:
            field_dict["name"] = name
        if unit_type_id is not UNSET:
            field_dict["unitTypeId"] = unit_type_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        unit_name_id = d.pop("unitNameId", UNSET)

        name = d.pop("name", UNSET)

        unit_type_id = d.pop("unitTypeId", UNSET)

        booking_room_rename_request = cls(
            unit_name_id=unit_name_id,
            name=name,
            unit_type_id=unit_type_id,
        )


        booking_room_rename_request.additional_properties = d
        return booking_room_rename_request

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
