from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.booking_setup_body_action import BookingSetupBodyAction
from ..models.booking_setup_body_pricing_type import BookingSetupBodyPricingType
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.booking_setup_body_advance_booking import BookingSetupBodyAdvanceBooking
  from ..models.booking_setup_body_contacts_item import BookingSetupBodyContactsItem
  from ..models.booking_setup_body_legal_entity import BookingSetupBodyLegalEntity
  from ..models.booking_setup_body_occupancy import BookingSetupBodyOccupancy
  from ..models.booking_setup_body_rooms_item import BookingSetupBodyRoomsItem





T = TypeVar("T", bound="BookingSetupBody")



@_attrs_define
class BookingSetupBody:
    """ 
        Attributes:
            action (BookingSetupBodyAction):
            listing_id (int | Unset): Repull listing id — required for `create-property`, `add-room` and `add-unit`. NOT a
                Booking.com Hotel ID. `listingId` is accepted as an alias.
            property_id (str | Unset): Booking.com Hotel ID — required for `add-room`, `add-unit`, `advance`, and the
                readiness/open/contacts/policies actions.
            room_id (int | Unset): Booking.com room id — required for `add-unit`. `GET
                /v1/channels/booking/properties/{listingId}/rooms` lists them. `roomId` is accepted as an alias.
            legal_entity_id (int | Unset): Optional override for `create-property`. Omit it: the legal entity this workspace
                already uses is resolved automatically. An id that carries another workspace's properties is refused with `403
                legal_entity_not_yours`. `legalEntityId` is accepted as an alias.
            legal_entity (BookingSetupBodyLegalEntity | Unset): Used by `create-property` ONLY when this workspace has no
                legal entity yet — one is registered with Booking.com from these details and used for the property. Ignored when
                the workspace already has one, so a second is never registered.
            name (str | Unset): `create-property`: the property name guests see on Booking.com. Default: the listing's guest
                title. 3–255 characters, no emoji, none of `| < >`, not all capitals. Rename later with `PATCH
                /v1/channels/booking/properties/{id}`. `propertyName` is accepted as an alias. Example: Maple Road Apartments.
            property_category (int | Unset): `create-property`: Booking.com property category, e.g. 201 Apartment, 220
                Holiday home, 213 Villa, 228 Chalet, 206 Resort. It decides the room's type (an Apartment property gets an
                Apartment room). Default: the category of the Booking.com property this listing is already on, else the
                listing's property type. `propertyCategory` is accepted as an alias. Example: 220.
            occupancy (BookingSetupBodyOccupancy | Unset): `create-property`: saved on the listing first (as `PUT
                /v1/listings/{id}/content` `occupancy` would), then the room is created from it. Same fields and rules as there.
            rooms (list[BookingSetupBodyRoomsItem] | Unset): `create-property`: the listing's rooms and the beds in each —
                what the Booking.com room's bedrooms and beds are built from. Saved on the listing first; same shape as `PUT
                /v1/listings/{id}/content` `rooms` (a full replacement). Example: [{'roomType': 'bedroom', 'beds': [{'bedType':
                'queen_bed', 'quantity': 1}]}, {'roomType': 'bedroom', 'beds': [{'bedType': 'single_bed', 'quantity': 2}]}].
            advance_booking (BookingSetupBodyAdvanceBooking | Unset): `create-property`: how far ahead guests can book on
                Booking.com, saved on the listing (`policies.booking.advanceBooking`) and sent once the rate plan exists.
                `min_hours` 0–8640, `max_days` 1–360. `advanceBooking` (with `minHours` / `maxDays`) is accepted as an alias.
            pricing_type (BookingSetupBodyPricingType | Unset): `create-property`: pricing type of the first room-rate, set
                as it is created (no price exists yet, so nothing is lost). `rlo` = one price with occupancy offsets, for up to
                `max_occupancy` (default: the room's max adults). `obp` and `los` only where Booking.com has enabled them for
                the property. Default: Booking.com's (`standard`). Change it later with `PATCH /v1/listings/{id}/rate-
                plans/{ratePlanId}` `pricingType` (which removes that rate's prices). `pricingType` is accepted as an alias.
                Example: standard.
            max_occupancy (int | Unset): `create-property` with `pricing_type: "rlo"` only. `maxOccupancy` is accepted as an
                alias. Example: 4.
            accepted_payment_types (list[int] | Unset): `create-property`: the payment methods the property accepts, as
                Booking.com payment type codes (developers.booking.com, "Booking.com payment type codes"); written to the
                property's settings (`accepted_payment_types`). The same block can be changed later with `POST
                /v1/channels/booking/content` `type: "settings"`. **Payments by Booking.com itself cannot be switched off
                through any Booking.com API** — only in the Extranet or by your Booking.com account manager.
                `acceptedPaymentTypes` is accepted as an alias. Example: [1, 2, 3].
            currency (str | Unset): `create-property` only. The currency the Booking.com property runs in (ISO 4217, e.g.
                `EUR`). Default: the listing's currency — never chosen for you. Booking.com allows only its listed currencies
                for the property's country (one, or two in its dual-currency countries, e.g. Tunisia: EUR or TND) and the
                currency can't be changed after the property is created, so it is checked before anything is created: one
                Booking.com doesn't allow is refused with `422 currency_not_allowed` naming the ones it does (`valid_values`).
                When it differs from the listing's currency, prices reach Booking.com only once FX conversion is on for this
                listing (`PUT /v1/listings/{id}/markups` with `fx`); see `nextSteps`. Example: EUR.
            copy_fees (bool | Unset): `create-property` only. `false` creates the property without copying the listing's
                fees (cleaning fee, pet fee) as Booking.com charges, now or on later publishes; set them with `PUT
                /v1/channels/booking/charges`. Default `true`. `copyFees` is accepted as an alias.
            leid (int | Unset): Legal entity id — required for `check-legal-status`. Only this workspace's own legal
                entities answer; any other id is `404`.
            contacts (list[BookingSetupBodyContactsItem] | Unset): Contacts payload for `set-contacts`.
     """

    action: BookingSetupBodyAction
    listing_id: int | Unset = UNSET
    property_id: str | Unset = UNSET
    room_id: int | Unset = UNSET
    legal_entity_id: int | Unset = UNSET
    legal_entity: BookingSetupBodyLegalEntity | Unset = UNSET
    name: str | Unset = UNSET
    property_category: int | Unset = UNSET
    occupancy: BookingSetupBodyOccupancy | Unset = UNSET
    rooms: list[BookingSetupBodyRoomsItem] | Unset = UNSET
    advance_booking: BookingSetupBodyAdvanceBooking | Unset = UNSET
    pricing_type: BookingSetupBodyPricingType | Unset = UNSET
    max_occupancy: int | Unset = UNSET
    accepted_payment_types: list[int] | Unset = UNSET
    currency: str | Unset = UNSET
    copy_fees: bool | Unset = UNSET
    leid: int | Unset = UNSET
    contacts: list[BookingSetupBodyContactsItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.booking_setup_body_advance_booking import BookingSetupBodyAdvanceBooking
        from ..models.booking_setup_body_contacts_item import BookingSetupBodyContactsItem
        from ..models.booking_setup_body_legal_entity import BookingSetupBodyLegalEntity
        from ..models.booking_setup_body_occupancy import BookingSetupBodyOccupancy
        from ..models.booking_setup_body_rooms_item import BookingSetupBodyRoomsItem
        action = self.action.value

        listing_id = self.listing_id

        property_id = self.property_id

        room_id = self.room_id

        legal_entity_id = self.legal_entity_id

        legal_entity: dict[str, Any] | Unset = UNSET
        if not isinstance(self.legal_entity, Unset):
            legal_entity = self.legal_entity.to_dict()

        name = self.name

        property_category = self.property_category

        occupancy: dict[str, Any] | Unset = UNSET
        if not isinstance(self.occupancy, Unset):
            occupancy = self.occupancy.to_dict()

        rooms: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.rooms, Unset):
            rooms = []
            for rooms_item_data in self.rooms:
                rooms_item = rooms_item_data.to_dict()
                rooms.append(rooms_item)



        advance_booking: dict[str, Any] | Unset = UNSET
        if not isinstance(self.advance_booking, Unset):
            advance_booking = self.advance_booking.to_dict()

        pricing_type: str | Unset = UNSET
        if not isinstance(self.pricing_type, Unset):
            pricing_type = self.pricing_type.value


        max_occupancy = self.max_occupancy

        accepted_payment_types: list[int] | Unset = UNSET
        if not isinstance(self.accepted_payment_types, Unset):
            accepted_payment_types = self.accepted_payment_types



        currency = self.currency

        copy_fees = self.copy_fees

        leid = self.leid

        contacts: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.contacts, Unset):
            contacts = []
            for contacts_item_data in self.contacts:
                contacts_item = contacts_item_data.to_dict()
                contacts.append(contacts_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "action": action,
        })
        if listing_id is not UNSET:
            field_dict["listing_id"] = listing_id
        if property_id is not UNSET:
            field_dict["property_id"] = property_id
        if room_id is not UNSET:
            field_dict["room_id"] = room_id
        if legal_entity_id is not UNSET:
            field_dict["legal_entity_id"] = legal_entity_id
        if legal_entity is not UNSET:
            field_dict["legal_entity"] = legal_entity
        if name is not UNSET:
            field_dict["name"] = name
        if property_category is not UNSET:
            field_dict["property_category"] = property_category
        if occupancy is not UNSET:
            field_dict["occupancy"] = occupancy
        if rooms is not UNSET:
            field_dict["rooms"] = rooms
        if advance_booking is not UNSET:
            field_dict["advance_booking"] = advance_booking
        if pricing_type is not UNSET:
            field_dict["pricing_type"] = pricing_type
        if max_occupancy is not UNSET:
            field_dict["max_occupancy"] = max_occupancy
        if accepted_payment_types is not UNSET:
            field_dict["accepted_payment_types"] = accepted_payment_types
        if currency is not UNSET:
            field_dict["currency"] = currency
        if copy_fees is not UNSET:
            field_dict["copy_fees"] = copy_fees
        if leid is not UNSET:
            field_dict["leid"] = leid
        if contacts is not UNSET:
            field_dict["contacts"] = contacts

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.booking_setup_body_advance_booking import BookingSetupBodyAdvanceBooking
        from ..models.booking_setup_body_contacts_item import BookingSetupBodyContactsItem
        from ..models.booking_setup_body_legal_entity import BookingSetupBodyLegalEntity
        from ..models.booking_setup_body_occupancy import BookingSetupBodyOccupancy
        from ..models.booking_setup_body_rooms_item import BookingSetupBodyRoomsItem
        d = dict(src_dict)
        action = BookingSetupBodyAction(d.pop("action"))




        listing_id = d.pop("listing_id", UNSET)

        property_id = d.pop("property_id", UNSET)

        room_id = d.pop("room_id", UNSET)

        legal_entity_id = d.pop("legal_entity_id", UNSET)

        _legal_entity = d.pop("legal_entity", UNSET)
        legal_entity: BookingSetupBodyLegalEntity | Unset
        if isinstance(_legal_entity,  Unset):
            legal_entity = UNSET
        else:
            legal_entity = BookingSetupBodyLegalEntity.from_dict(_legal_entity)




        name = d.pop("name", UNSET)

        property_category = d.pop("property_category", UNSET)

        _occupancy = d.pop("occupancy", UNSET)
        occupancy: BookingSetupBodyOccupancy | Unset
        if isinstance(_occupancy,  Unset):
            occupancy = UNSET
        else:
            occupancy = BookingSetupBodyOccupancy.from_dict(_occupancy)




        _rooms = d.pop("rooms", UNSET)
        rooms: list[BookingSetupBodyRoomsItem] | Unset = UNSET
        if _rooms is not UNSET:
            rooms = []
            for rooms_item_data in _rooms:
                rooms_item = BookingSetupBodyRoomsItem.from_dict(rooms_item_data)



                rooms.append(rooms_item)


        _advance_booking = d.pop("advance_booking", UNSET)
        advance_booking: BookingSetupBodyAdvanceBooking | Unset
        if isinstance(_advance_booking,  Unset):
            advance_booking = UNSET
        else:
            advance_booking = BookingSetupBodyAdvanceBooking.from_dict(_advance_booking)




        _pricing_type = d.pop("pricing_type", UNSET)
        pricing_type: BookingSetupBodyPricingType | Unset
        if isinstance(_pricing_type,  Unset):
            pricing_type = UNSET
        else:
            pricing_type = BookingSetupBodyPricingType(_pricing_type)




        max_occupancy = d.pop("max_occupancy", UNSET)

        accepted_payment_types = cast(list[int], d.pop("accepted_payment_types", UNSET))


        currency = d.pop("currency", UNSET)

        copy_fees = d.pop("copy_fees", UNSET)

        leid = d.pop("leid", UNSET)

        _contacts = d.pop("contacts", UNSET)
        contacts: list[BookingSetupBodyContactsItem] | Unset = UNSET
        if _contacts is not UNSET:
            contacts = []
            for contacts_item_data in _contacts:
                contacts_item = BookingSetupBodyContactsItem.from_dict(contacts_item_data)



                contacts.append(contacts_item)


        booking_setup_body = cls(
            action=action,
            listing_id=listing_id,
            property_id=property_id,
            room_id=room_id,
            legal_entity_id=legal_entity_id,
            legal_entity=legal_entity,
            name=name,
            property_category=property_category,
            occupancy=occupancy,
            rooms=rooms,
            advance_booking=advance_booking,
            pricing_type=pricing_type,
            max_occupancy=max_occupancy,
            accepted_payment_types=accepted_payment_types,
            currency=currency,
            copy_fees=copy_fees,
            leid=leid,
            contacts=contacts,
        )


        booking_setup_body.additional_properties = d
        return booking_setup_body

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
