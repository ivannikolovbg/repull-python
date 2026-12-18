from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.booking_room_rename_request_bathroom_details_item import BookingRoomRenameRequestBathroomDetailsItem





T = TypeVar("T", bound="BookingRoomRenameRequest")



@_attrs_define
class BookingRoomRenameRequest:
    """ Body of `PATCH /v1/channels/booking/properties/{id}/rooms/{roomId}`. Send any of: a new name (`unitNameId` or
    `name`, optionally with `unitTypeId`); the room's occupancy (`maxGuests`, `maxAdults`, `maxChildren`); its bathrooms
    (`bathrooms` as a count, or `bathroomDetails` as the layout). Any other field is refused: prices, availability and
    restrictions are never sent from here.

        Attributes:
            max_guests (int | Unset): Max guests in the room. Example: 6.
            max_adults (int | Unset): Max adults, at most max guests. Booking.com prices an RLO rate for up to this many
                adults. Example: 4.
            max_children (int | Unset): Max children (ages 3-17), at most max guests. Infants are left as they are. Example:
                2.
            bathrooms (int | Unset): How many bathrooms the room has. Booking.com's existing bathrooms (and where they are)
                are kept; private ones are added or the last ones removed to reach the count. Send this or `bathroomDetails`.
                Example: 2.
            bathroom_details (list[BookingRoomRenameRequestBathroomDetailsItem] | Unset): The room's bathrooms, exactly:
                replaces what Booking.com has. `[]` removes them all. Send this or `bathrooms`. Example: [{'type': 'private',
                'location': 'ensuite'}, {'type': 'private', 'location': 'inside_the_unit'}].
            unit_name_id (int | Unset): Booking.com unit name id, from `GET …/rooms/{roomId}/names`. Example: 865.
            name (str | Unset): The exact text of a Booking.com unit name (case-insensitive), resolved to its id. Example:
                One-Bedroom Apartment.
            unit_type_id (int | Unset): Change the room's unit type too (one of `unitTypes[].unitTypeId` from `GET
                …/rooms/{roomId}/names`). Needs a name of that type. The room's beds and sub-rooms stay as they are. Example:
                29.
     """

    max_guests: int | Unset = UNSET
    max_adults: int | Unset = UNSET
    max_children: int | Unset = UNSET
    bathrooms: int | Unset = UNSET
    bathroom_details: list[BookingRoomRenameRequestBathroomDetailsItem] | Unset = UNSET
    unit_name_id: int | Unset = UNSET
    name: str | Unset = UNSET
    unit_type_id: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.booking_room_rename_request_bathroom_details_item import BookingRoomRenameRequestBathroomDetailsItem
        max_guests = self.max_guests

        max_adults = self.max_adults

        max_children = self.max_children

        bathrooms = self.bathrooms

        bathroom_details: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.bathroom_details, Unset):
            bathroom_details = []
            for bathroom_details_item_data in self.bathroom_details:
                bathroom_details_item = bathroom_details_item_data.to_dict()
                bathroom_details.append(bathroom_details_item)



        unit_name_id = self.unit_name_id

        name = self.name

        unit_type_id = self.unit_type_id


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if max_guests is not UNSET:
            field_dict["maxGuests"] = max_guests
        if max_adults is not UNSET:
            field_dict["maxAdults"] = max_adults
        if max_children is not UNSET:
            field_dict["maxChildren"] = max_children
        if bathrooms is not UNSET:
            field_dict["bathrooms"] = bathrooms
        if bathroom_details is not UNSET:
            field_dict["bathroomDetails"] = bathroom_details
        if unit_name_id is not UNSET:
            field_dict["unitNameId"] = unit_name_id
        if name is not UNSET:
            field_dict["name"] = name
        if unit_type_id is not UNSET:
            field_dict["unitTypeId"] = unit_type_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.booking_room_rename_request_bathroom_details_item import BookingRoomRenameRequestBathroomDetailsItem
        d = dict(src_dict)
        max_guests = d.pop("maxGuests", UNSET)

        max_adults = d.pop("maxAdults", UNSET)

        max_children = d.pop("maxChildren", UNSET)

        bathrooms = d.pop("bathrooms", UNSET)

        _bathroom_details = d.pop("bathroomDetails", UNSET)
        bathroom_details: list[BookingRoomRenameRequestBathroomDetailsItem] | Unset = UNSET
        if _bathroom_details is not UNSET:
            bathroom_details = []
            for bathroom_details_item_data in _bathroom_details:
                bathroom_details_item = BookingRoomRenameRequestBathroomDetailsItem.from_dict(bathroom_details_item_data)



                bathroom_details.append(bathroom_details_item)


        unit_name_id = d.pop("unitNameId", UNSET)

        name = d.pop("name", UNSET)

        unit_type_id = d.pop("unitTypeId", UNSET)

        booking_room_rename_request = cls(
            max_guests=max_guests,
            max_adults=max_adults,
            max_children=max_children,
            bathrooms=bathrooms,
            bathroom_details=bathroom_details,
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
