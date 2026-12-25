from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.booking_room_settings_response_changed_item import BookingRoomSettingsResponseChangedItem
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.booking_room_settings_response_bathrooms_item import BookingRoomSettingsResponseBathroomsItem
  from ..models.booking_room_settings_response_errors_type_0 import BookingRoomSettingsResponseErrorsType0
  from ..models.booking_room_settings_response_occupancy import BookingRoomSettingsResponseOccupancy
  from ..models.booking_room_settings_response_previous import BookingRoomSettingsResponsePrevious
  from ..models.import_notice import ImportNotice





T = TypeVar("T", bound="BookingRoomSettingsResponse")



@_attrs_define
class BookingRoomSettingsResponse:
    """ A Booking.com room's occupancy and bathrooms, read live from Booking.com (after the change, on a PATCH).

        Attributes:
            hotel_id (str | Unset):  Example: 17319836.
            listing_id (str | Unset):  Example: 30084.
            room_id (str | Unset):  Example: 1731983601.
            occupancy (BookingRoomSettingsResponseOccupancy | Unset):
            bathrooms (list[BookingRoomSettingsResponseBathroomsItem] | Unset):
            changed (list[BookingRoomSettingsResponseChangedItem] | Unset): PATCH only: what reached Booking.com. Empty when
                the room already had these values.
            errors (BookingRoomSettingsResponseErrorsType0 | None | Unset): PATCH only: a part Booking.com refused while
                another part landed, with Booking.com's reason.
            stored_on_listing_id (None | str | Unset): PATCH only: the listing that owns this room now stores the same
                values, so `POST /v1/listings/{id}/publish/booking` keeps them. Null when no listing in this workspace owns the
                room.
            previous (BookingRoomSettingsResponsePrevious | Unset): PATCH only: the occupancy and bathrooms before the
                change.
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
    occupancy: BookingRoomSettingsResponseOccupancy | Unset = UNSET
    bathrooms: list[BookingRoomSettingsResponseBathroomsItem] | Unset = UNSET
    changed: list[BookingRoomSettingsResponseChangedItem] | Unset = UNSET
    errors: BookingRoomSettingsResponseErrorsType0 | None | Unset = UNSET
    stored_on_listing_id: None | str | Unset = UNSET
    previous: BookingRoomSettingsResponsePrevious | Unset = UNSET
    import_notice: ImportNotice | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.booking_room_settings_response_bathrooms_item import BookingRoomSettingsResponseBathroomsItem
        from ..models.booking_room_settings_response_errors_type_0 import BookingRoomSettingsResponseErrorsType0
        from ..models.booking_room_settings_response_occupancy import BookingRoomSettingsResponseOccupancy
        from ..models.booking_room_settings_response_previous import BookingRoomSettingsResponsePrevious
        from ..models.import_notice import ImportNotice
        hotel_id = self.hotel_id

        listing_id = self.listing_id

        room_id = self.room_id

        occupancy: dict[str, Any] | Unset = UNSET
        if not isinstance(self.occupancy, Unset):
            occupancy = self.occupancy.to_dict()

        bathrooms: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.bathrooms, Unset):
            bathrooms = []
            for bathrooms_item_data in self.bathrooms:
                bathrooms_item = bathrooms_item_data.to_dict()
                bathrooms.append(bathrooms_item)



        changed: list[str] | Unset = UNSET
        if not isinstance(self.changed, Unset):
            changed = []
            for changed_item_data in self.changed:
                changed_item = changed_item_data.value
                changed.append(changed_item)



        errors: dict[str, Any] | None | Unset
        if isinstance(self.errors, Unset):
            errors = UNSET
        elif isinstance(self.errors, BookingRoomSettingsResponseErrorsType0):
            errors = self.errors.to_dict()
        else:
            errors = self.errors

        stored_on_listing_id: None | str | Unset
        if isinstance(self.stored_on_listing_id, Unset):
            stored_on_listing_id = UNSET
        else:
            stored_on_listing_id = self.stored_on_listing_id

        previous: dict[str, Any] | Unset = UNSET
        if not isinstance(self.previous, Unset):
            previous = self.previous.to_dict()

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
        if occupancy is not UNSET:
            field_dict["occupancy"] = occupancy
        if bathrooms is not UNSET:
            field_dict["bathrooms"] = bathrooms
        if changed is not UNSET:
            field_dict["changed"] = changed
        if errors is not UNSET:
            field_dict["errors"] = errors
        if stored_on_listing_id is not UNSET:
            field_dict["storedOnListingId"] = stored_on_listing_id
        if previous is not UNSET:
            field_dict["previous"] = previous
        if import_notice is not UNSET:
            field_dict["importNotice"] = import_notice

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.booking_room_settings_response_bathrooms_item import BookingRoomSettingsResponseBathroomsItem
        from ..models.booking_room_settings_response_errors_type_0 import BookingRoomSettingsResponseErrorsType0
        from ..models.booking_room_settings_response_occupancy import BookingRoomSettingsResponseOccupancy
        from ..models.booking_room_settings_response_previous import BookingRoomSettingsResponsePrevious
        from ..models.import_notice import ImportNotice
        d = dict(src_dict)
        hotel_id = d.pop("hotelId", UNSET)

        listing_id = d.pop("listingId", UNSET)

        room_id = d.pop("roomId", UNSET)

        _occupancy = d.pop("occupancy", UNSET)
        occupancy: BookingRoomSettingsResponseOccupancy | Unset
        if isinstance(_occupancy,  Unset):
            occupancy = UNSET
        else:
            occupancy = BookingRoomSettingsResponseOccupancy.from_dict(_occupancy)




        _bathrooms = d.pop("bathrooms", UNSET)
        bathrooms: list[BookingRoomSettingsResponseBathroomsItem] | Unset = UNSET
        if _bathrooms is not UNSET:
            bathrooms = []
            for bathrooms_item_data in _bathrooms:
                bathrooms_item = BookingRoomSettingsResponseBathroomsItem.from_dict(bathrooms_item_data)



                bathrooms.append(bathrooms_item)


        _changed = d.pop("changed", UNSET)
        changed: list[BookingRoomSettingsResponseChangedItem] | Unset = UNSET
        if _changed is not UNSET:
            changed = []
            for changed_item_data in _changed:
                changed_item = BookingRoomSettingsResponseChangedItem(changed_item_data)



                changed.append(changed_item)


        def _parse_errors(data: object) -> BookingRoomSettingsResponseErrorsType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                errors_type_0 = BookingRoomSettingsResponseErrorsType0.from_dict(data)



                return errors_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BookingRoomSettingsResponseErrorsType0 | None | Unset, data)

        errors = _parse_errors(d.pop("errors", UNSET))


        def _parse_stored_on_listing_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        stored_on_listing_id = _parse_stored_on_listing_id(d.pop("storedOnListingId", UNSET))


        _previous = d.pop("previous", UNSET)
        previous: BookingRoomSettingsResponsePrevious | Unset
        if isinstance(_previous,  Unset):
            previous = UNSET
        else:
            previous = BookingRoomSettingsResponsePrevious.from_dict(_previous)




        _import_notice = d.pop("importNotice", UNSET)
        import_notice: ImportNotice | Unset
        if isinstance(_import_notice,  Unset):
            import_notice = UNSET
        else:
            import_notice = ImportNotice.from_dict(_import_notice)




        booking_room_settings_response = cls(
            hotel_id=hotel_id,
            listing_id=listing_id,
            room_id=room_id,
            occupancy=occupancy,
            bathrooms=bathrooms,
            changed=changed,
            errors=errors,
            stored_on_listing_id=stored_on_listing_id,
            previous=previous,
            import_notice=import_notice,
        )


        booking_room_settings_response.additional_properties = d
        return booking_room_settings_response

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
