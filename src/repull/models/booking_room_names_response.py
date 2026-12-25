from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.booking_room_names_response_names_item import BookingRoomNamesResponseNamesItem
  from ..models.booking_room_names_response_unit_types_item import BookingRoomNamesResponseUnitTypesItem
  from ..models.import_notice import ImportNotice





T = TypeVar("T", bound="BookingRoomNamesResponse")



@_attrs_define
class BookingRoomNamesResponse:
    """ Returned by `GET /v1/channels/booking/properties/{id}/rooms/{roomId}/names`: the names the room can take.

        Attributes:
            hotel_id (str | Unset): Booking.com hotel id of the room.
            listing_id (str | Unset): Repull listing id echoed back.
            room_id (str | Unset): Booking.com room id.
            room_name (None | str | Unset): The room's name on Booking.com now. Example: Apartment.
            unit_name_id (None | str | Unset):  Example: 9.
            unit_type_id (None | str | Unset): The room's unit type. Example: 1.
            unit_type_name (None | str | Unset):  Example: Apartment.
            bedrooms (int | Unset): Bedrooms of the room on Booking.com. Names that state another bedroom count are left
                out. Example: 1.
            names_for_unit_type_id (str | Unset): The unit type `names` belongs to: the room's own, or `?unitTypeId=`.
                Example: 1.
            names (list[BookingRoomNamesResponseNamesItem] | Unset):
            unit_types (list[BookingRoomNamesResponseUnitTypesItem] | Unset): The unit types a room can be given, for
                `unitTypeId`.
            import_notice (ImportNotice | Unset): Added to the body of every data read (reservations, conversations and
                messages, listings and properties, calendar, transactions and payouts, reviews, guests, inquiries, summaries —
                unified and per channel) while an import of a connected account in scope is still running: the first import
                after connecting, a room mapping or a reconnect. Lists, totals and counts in that response are not final — an
                item not imported yet is missing, not absent. A per-channel read is in scope of that channel's imports, and
                `?account_id=` narrows it to that account. The same response's `dataFreshness` says `reason: "importing"`. It
                disappears once the import completes (the `account.import.completed` webhook) or fails. Tell the user the import
                is still running; never present missing items as empty or totals as final.
     """

    hotel_id: str | Unset = UNSET
    listing_id: str | Unset = UNSET
    room_id: str | Unset = UNSET
    room_name: None | str | Unset = UNSET
    unit_name_id: None | str | Unset = UNSET
    unit_type_id: None | str | Unset = UNSET
    unit_type_name: None | str | Unset = UNSET
    bedrooms: int | Unset = UNSET
    names_for_unit_type_id: str | Unset = UNSET
    names: list[BookingRoomNamesResponseNamesItem] | Unset = UNSET
    unit_types: list[BookingRoomNamesResponseUnitTypesItem] | Unset = UNSET
    import_notice: ImportNotice | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.booking_room_names_response_names_item import BookingRoomNamesResponseNamesItem
        from ..models.booking_room_names_response_unit_types_item import BookingRoomNamesResponseUnitTypesItem
        from ..models.import_notice import ImportNotice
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

        names_for_unit_type_id = self.names_for_unit_type_id

        names: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.names, Unset):
            names = []
            for names_item_data in self.names:
                names_item = names_item_data.to_dict()
                names.append(names_item)



        unit_types: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.unit_types, Unset):
            unit_types = []
            for unit_types_item_data in self.unit_types:
                unit_types_item = unit_types_item_data.to_dict()
                unit_types.append(unit_types_item)



        import_notice: dict[str, Any] | Unset = UNSET
        if not isinstance(self.import_notice, Unset):
            import_notice = self.import_notice.to_dict()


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
        if names_for_unit_type_id is not UNSET:
            field_dict["namesForUnitTypeId"] = names_for_unit_type_id
        if names is not UNSET:
            field_dict["names"] = names
        if unit_types is not UNSET:
            field_dict["unitTypes"] = unit_types
        if import_notice is not UNSET:
            field_dict["importNotice"] = import_notice

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.booking_room_names_response_names_item import BookingRoomNamesResponseNamesItem
        from ..models.booking_room_names_response_unit_types_item import BookingRoomNamesResponseUnitTypesItem
        from ..models.import_notice import ImportNotice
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

        names_for_unit_type_id = d.pop("namesForUnitTypeId", UNSET)

        _names = d.pop("names", UNSET)
        names: list[BookingRoomNamesResponseNamesItem] | Unset = UNSET
        if _names is not UNSET:
            names = []
            for names_item_data in _names:
                names_item = BookingRoomNamesResponseNamesItem.from_dict(names_item_data)



                names.append(names_item)


        _unit_types = d.pop("unitTypes", UNSET)
        unit_types: list[BookingRoomNamesResponseUnitTypesItem] | Unset = UNSET
        if _unit_types is not UNSET:
            unit_types = []
            for unit_types_item_data in _unit_types:
                unit_types_item = BookingRoomNamesResponseUnitTypesItem.from_dict(unit_types_item_data)



                unit_types.append(unit_types_item)


        _import_notice = d.pop("importNotice", UNSET)
        import_notice: ImportNotice | Unset
        if isinstance(_import_notice,  Unset):
            import_notice = UNSET
        else:
            import_notice = ImportNotice.from_dict(_import_notice)




        booking_room_names_response = cls(
            hotel_id=hotel_id,
            listing_id=listing_id,
            room_id=room_id,
            room_name=room_name,
            unit_name_id=unit_name_id,
            unit_type_id=unit_type_id,
            unit_type_name=unit_type_name,
            bedrooms=bedrooms,
            names_for_unit_type_id=names_for_unit_type_id,
            names=names,
            unit_types=unit_types,
            import_notice=import_notice,
        )


        booking_room_names_response.additional_properties = d
        return booking_room_names_response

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
