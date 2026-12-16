from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.booking_room_rename_response_previous import BookingRoomRenameResponsePrevious





T = TypeVar("T", bound="BookingRoomRenameResponse")



@_attrs_define
class BookingRoomRenameResponse:
    """ Returned by `PATCH /v1/channels/booking/properties/{id}/rooms/{roomId}`: the room as Booking.com holds it after the
    change, read back from Booking.com.

        Attributes:
            hotel_id (str | Unset): Booking.com hotel id of the room.
            listing_id (str | Unset): Repull listing id echoed back.
            room_id (str | Unset): Booking.com room id.
            room_name (None | str | Unset): The name Booking.com now shows for the room. Example: One-Bedroom Apartment.
            unit_name_id (None | str | Unset): Booking.com unit name id of `roomName`. Example: 865.
            unit_type_id (None | str | Unset): Booking.com unit type id of the room. Example: 1.
            unit_type_name (None | str | Unset):  Example: Apartment.
            bedrooms (int | Unset): Bedrooms of the room on Booking.com. Example: 1.
            changed (bool | Unset): `false` when the room already had this name and type; nothing was sent to Booking.com.
            stored (bool | Unset): Repull's stored copy of the room was updated, so `GET …/rooms` shows the new name.
            previous (BookingRoomRenameResponsePrevious | Unset): The room before the change.
     """

    hotel_id: str | Unset = UNSET
    listing_id: str | Unset = UNSET
    room_id: str | Unset = UNSET
    room_name: None | str | Unset = UNSET
    unit_name_id: None | str | Unset = UNSET
    unit_type_id: None | str | Unset = UNSET
    unit_type_name: None | str | Unset = UNSET
    bedrooms: int | Unset = UNSET
    changed: bool | Unset = UNSET
    stored: bool | Unset = UNSET
    previous: BookingRoomRenameResponsePrevious | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.booking_room_rename_response_previous import BookingRoomRenameResponsePrevious
        hotel_id = self.hotel_id

        listing_id = self.listing_id

        room_id = self.room_id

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

        unit_type_name: None | str | Unset
        if isinstance(self.unit_type_name, Unset):
            unit_type_name = UNSET
        else:
            unit_type_name = self.unit_type_name

        bedrooms = self.bedrooms

        changed = self.changed

        stored = self.stored

        previous: dict[str, Any] | Unset = UNSET
        if not isinstance(self.previous, Unset):
            previous = self.previous.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if hotel_id is not UNSET:
            field_dict["hotelId"] = hotel_id
        if listing_id is not UNSET:
            field_dict["listingId"] = listing_id
        if room_id is not UNSET:
            field_dict["roomId"] = room_id
        if room_name is not UNSET:
            field_dict["roomName"] = room_name
        if unit_name_id is not UNSET:
            field_dict["unitNameId"] = unit_name_id
        if unit_type_id is not UNSET:
            field_dict["unitTypeId"] = unit_type_id
        if unit_type_name is not UNSET:
            field_dict["unitTypeName"] = unit_type_name
        if bedrooms is not UNSET:
            field_dict["bedrooms"] = bedrooms
        if changed is not UNSET:
            field_dict["changed"] = changed
        if stored is not UNSET:
            field_dict["stored"] = stored
        if previous is not UNSET:
            field_dict["previous"] = previous

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.booking_room_rename_response_previous import BookingRoomRenameResponsePrevious
        d = dict(src_dict)
        hotel_id = d.pop("hotelId", UNSET)

        listing_id = d.pop("listingId", UNSET)

        room_id = d.pop("roomId", UNSET)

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


        def _parse_unit_type_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unit_type_name = _parse_unit_type_name(d.pop("unitTypeName", UNSET))


        bedrooms = d.pop("bedrooms", UNSET)

        changed = d.pop("changed", UNSET)

        stored = d.pop("stored", UNSET)

        _previous = d.pop("previous", UNSET)
        previous: BookingRoomRenameResponsePrevious | Unset
        if isinstance(_previous,  Unset):
            previous = UNSET
        else:
            previous = BookingRoomRenameResponsePrevious.from_dict(_previous)




        booking_room_rename_response = cls(
            hotel_id=hotel_id,
            listing_id=listing_id,
            room_id=room_id,
            room_name=room_name,
            unit_name_id=unit_name_id,
            unit_type_id=unit_type_id,
            unit_type_name=unit_type_name,
            bedrooms=bedrooms,
            changed=changed,
            stored=stored,
            previous=previous,
        )


        booking_room_rename_response.additional_properties = d
        return booking_room_rename_response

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
