from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="BookingRoomNamesResponseNamesItem")



@_attrs_define
class BookingRoomNamesResponseNamesItem:
    """ 
        Attributes:
            unit_name_id (str | Unset): Send as `unitNameId` to rename. Example: 865.
            name (str | Unset):  Example: One-Bedroom Apartment.
            bedrooms (int | None | Unset): Bedrooms the name states (0 for a studio); null when it states none. Example: 1.
            current (bool | Unset): The room has this name now.
            in_use (bool | Unset): Another room of the property has this name; Booking.com would refuse it (`409
                room_name_taken`).
     """

    unit_name_id: str | Unset = UNSET
    name: str | Unset = UNSET
    bedrooms: int | None | Unset = UNSET
    current: bool | Unset = UNSET
    in_use: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        unit_name_id = self.unit_name_id

        name = self.name

        bedrooms: int | None | Unset
        if isinstance(self.bedrooms, Unset):
            bedrooms = UNSET
        else:
            bedrooms = self.bedrooms

        current = self.current

        in_use = self.in_use


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if unit_name_id is not UNSET:
            field_dict["unitNameId"] = unit_name_id
        if name is not UNSET:
            field_dict["name"] = name
        if bedrooms is not UNSET:
            field_dict["bedrooms"] = bedrooms
        if current is not UNSET:
            field_dict["current"] = current
        if in_use is not UNSET:
            field_dict["inUse"] = in_use

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        unit_name_id = d.pop("unitNameId", UNSET)

        name = d.pop("name", UNSET)

        def _parse_bedrooms(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        bedrooms = _parse_bedrooms(d.pop("bedrooms", UNSET))


        current = d.pop("current", UNSET)

        in_use = d.pop("inUse", UNSET)

        booking_room_names_response_names_item = cls(
            unit_name_id=unit_name_id,
            name=name,
            bedrooms=bedrooms,
            current=current,
            in_use=in_use,
        )


        booking_room_names_response_names_item.additional_properties = d
        return booking_room_names_response_names_item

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
