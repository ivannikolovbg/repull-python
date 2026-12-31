from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.listing_kind import ListingKind
from ..models.listing_status import ListingStatus
from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.airbnb_access import AirbnbAccess
  from ..models.airbnb_listing_standing import AirbnbListingStanding
  from ..models.import_notice import ImportNotice
  from ..models.listing_address import ListingAddress
  from ..models.listing_amenity import ListingAmenity
  from ..models.listing_capabilities import ListingCapabilities
  from ..models.listing_channel import ListingChannel
  from ..models.listing_content import ListingContent
  from ..models.listing_content_photo import ListingContentPhoto
  from ..models.listing_details import ListingDetails
  from ..models.listing_fee import ListingFee
  from ..models.listing_hotel_type_0 import ListingHotelType0
  from ..models.listing_parent_type_0 import ListingParentType0
  from ..models.listing_policies import ListingPolicies
  from ..models.listing_pricing_settings import ListingPricingSettings
  from ..models.listing_room import ListingRoom
  from ..models.listing_rules import ListingRules
  from ..models.listing_tax import ListingTax
  from ..models.listing_units_item import ListingUnitsItem





T = TypeVar("T", bound="GetListingResponse200")



@_attrs_define
class GetListingResponse200:
    """ 
        Attributes:
            capabilities (ListingCapabilities | Unset): `GET /v1/listings/{id}` only. What the API can do with this listing:
                `reservations` (bookings, incl. several units in one booking), `inventory` (unit blocks and group holds),
                `ratePlans` (rate plans on its Booking.com / Expedia property). `pms` is present when a connected PMS manages
                it.
            kind (ListingKind | Unset): `room_type` when the listing is a multi-unit listing — it sells several identical
                units (a hotel room type, a Guesty multi-unit listing, a Booking.com room with several rooms, an Airbnb multi-
                unit listing: `unitCount` > 1) — or is a hotel PMS room type; `home` otherwise. See the Hotels & multi-unit
                guide.
            parent (ListingParentType0 | None | Unset): The multi-unit listing this listing is one unit of (a Guesty multi-
                unit listing's unit, which has its own calendar and stays). The parent lists it in `units[]` with this listing's
                id as `units[].listingId`. `null` otherwise.
            hotel (ListingHotelType0 | None | Unset): The hotel the listing belongs to: a hotel PMS hotel (Cloudbeds, Mews),
                a Booking.com property with several room types or rooms, or an Airbnb property the listing is grouped into.
                `null` for a standalone home. `GET /v1/hotels/{id}` lists its room types.
            unit_count (int | Unset): How many units (rooms) this listing sells: the hotel PMS rooms of the room type, the
                units of a Guesty multi-unit listing, the room count on Booking.com, the units Airbnb sells on this listing, or
                1 for a home. Set it on an Airbnb listing with `PATCH /v1/listings/{id}` `{ "unitCount": N }` to turn on multi-
                unit writes. Units left per night are `availableUnits` on `GET /v1/availability/{propertyId}`, and which unit is
                free is `units` there.
            units (list[ListingUnitsItem] | Unset): `GET /v1/listings/{id}` only. The units under the listing: a Mews or
                Cloudbeds room type's rooms, or a Guesty multi-unit listing's units; empty for a single home. Same items as `GET
                /v1/listings/{id}/units`.
            id (str | Unset): Repull listing id
            name (str | Unset): The host's internal nickname for the listing. Example: I - Stafford Apartment.
            public_name (None | str | Unset): The title guests see on the channel (e.g. the Airbnb listing title). `name` is
                the host's internal nickname for the listing; show `publicName` in anything a guest or end user reads. Present
                on inactive rows too. Example: Bright single room near the centre.
            address (ListingAddress | Unset): The listing's postal address, unit included. Each part is read from the
                listing first, then from the connected channels (Airbnb, Vrbo, Booking.com). On an inactive row only `city` is
                present.
            currency (None | str | Unset): `GET /v1/listings/{id}` only. The listing's currency — what its calendar prices
                are in. Each channel reads prices in its own `channels[].channelCurrency`; when they differ, prices reach that
                channel only with FX conversion on (`channels[].fx`). See https://repull.dev/docs/currencies. Example: USD.
            latitude (None | str | Unset): `GET /v1/listings/{id}` only. Map pin latitude in decimal degrees, as a string;
                the same value as `GET /v1/properties/{id}`. Null when the listing has no coordinates. Example: 25.7617.
            longitude (None | str | Unset): `GET /v1/listings/{id}` only. Map pin longitude in decimal degrees, as a string;
                the same value as `GET /v1/properties/{id}`. Null when the listing has no coordinates. Example: -80.1918.
            thumbnail_url (None | str | Unset): Cover photo URL. Always present on an active listing. On an **inactive** one
                it is present only when the caller passes `?include=thumbnail`; `null` means the listing has no cover photo
                stored, absent means the expansion was not requested.
            status (ListingStatus | Unset):
            channels (list[ListingChannel] | Unset): Channels (Airbnb, Booking, VRBO, etc.) the listing is connected to.
            airbnb_access (AirbnbAccess | Unset):
            airbnb_standing (AirbnbListingStanding | Unset): The listing's standing on Airbnb: Guest Favorite, its quality
                score, and whether its primary host is a Superhost — as Airbnb last reported them, kept current on import,
                refresh (`POST /v1/listings/{id}/pull/airbnb`) and Airbnb's listing webhook. A value Airbnb has not given is
                `null` (unknown), never `false`. Filter on it with `?guest_favorite=true|false` on `GET /v1/listings` and `GET
                /v1/properties`.
            amenities (list[ListingAmenity] | Unset): Amenity rows for the listing. **Only present when the caller passes
                `?include=amenities`.** Empty array (`[]`) when the listing has no amenity rows.
            content (ListingContent | None | Unset): **Only present when the caller passes `?include=content`.** Sourced
                from `listings_descriptions` for the `en` locale. `null` when the listing has no description row stored (vs the
                field being absent — that signals the caller did not opt into the expansion).
            details (ListingDetails | None | Unset): **Only present when the caller passes `?include=details`.** Sourced
                from `listings_details`. `null` when the listing has no details row stored (vs the field being absent — that
                signals the caller did not opt into the expansion).
            rooms (list[ListingRoom] | Unset): **Only present with `?include=rooms`.** Each room and its beds. `[]` when
                none are stored.
            policies (ListingPolicies | None | Unset): **Only present with `?include=policies`.** Cancellation, house rules,
                check-in and check-out, pets/smoking/events/children, quiet hours, deposit.
            rules (ListingRules | None | Unset): **Only present with `?include=rules`.** Stay rules: min/max nights, booking
                window, advance notice, preparation time, and whether booking requests are allowed.
            pricing (ListingPricingSettings | None | Unset): **Only present with `?include=pricing`.** Standing prices: base
                and weekend rate, cleaning and extra-guest fees, deposit, weekly/monthly discounts. `null` when none are stored.
            fees (list[ListingFee] | Unset): **Only present with `?include=fees`.** Every fee, the cleaning fee included,
                whatever channel or PMS it came from. `[]` when none.
            taxes (list[ListingTax] | Unset): **Only present with `?include=taxes`.** Taxes charged to the guest. `[]` when
                none.
            photos (list[ListingContentPhoto] | Unset): **Only present with `?include=photos`.** The listing photos in
                display order.
            created_at (datetime.datetime | Unset):
            updated_at (datetime.datetime | Unset):
            import_notice (ImportNotice | Unset): Added to the body of every data read (reservations, conversations and
                messages, listings and properties, calendar, transactions and payouts, reviews, guests, inquiries, summaries —
                unified and per channel) while an import of a connected account in scope is still running: the first import
                after connecting, a room mapping or a reconnect. Lists, totals and counts in that response are not final — an
                item not imported yet is missing, not absent. A per-channel read is in scope of that channel's imports, and
                `?account_id=` narrows it to that account. The same response's `dataFreshness` says `reason: "importing"`. It
                disappears once the import completes (the `account.import.completed` webhook) or fails. Tell the user the import
                is still running; never present missing items as empty or totals as final.
     """

    capabilities: ListingCapabilities | Unset = UNSET
    kind: ListingKind | Unset = UNSET
    parent: ListingParentType0 | None | Unset = UNSET
    hotel: ListingHotelType0 | None | Unset = UNSET
    unit_count: int | Unset = UNSET
    units: list[ListingUnitsItem] | Unset = UNSET
    id: str | Unset = UNSET
    name: str | Unset = UNSET
    public_name: None | str | Unset = UNSET
    address: ListingAddress | Unset = UNSET
    currency: None | str | Unset = UNSET
    latitude: None | str | Unset = UNSET
    longitude: None | str | Unset = UNSET
    thumbnail_url: None | str | Unset = UNSET
    status: ListingStatus | Unset = UNSET
    channels: list[ListingChannel] | Unset = UNSET
    airbnb_access: AirbnbAccess | Unset = UNSET
    airbnb_standing: AirbnbListingStanding | Unset = UNSET
    amenities: list[ListingAmenity] | Unset = UNSET
    content: ListingContent | None | Unset = UNSET
    details: ListingDetails | None | Unset = UNSET
    rooms: list[ListingRoom] | Unset = UNSET
    policies: ListingPolicies | None | Unset = UNSET
    rules: ListingRules | None | Unset = UNSET
    pricing: ListingPricingSettings | None | Unset = UNSET
    fees: list[ListingFee] | Unset = UNSET
    taxes: list[ListingTax] | Unset = UNSET
    photos: list[ListingContentPhoto] | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    import_notice: ImportNotice | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.airbnb_access import AirbnbAccess
        from ..models.airbnb_listing_standing import AirbnbListingStanding
        from ..models.import_notice import ImportNotice
        from ..models.listing_address import ListingAddress
        from ..models.listing_amenity import ListingAmenity
        from ..models.listing_capabilities import ListingCapabilities
        from ..models.listing_channel import ListingChannel
        from ..models.listing_content import ListingContent
        from ..models.listing_content_photo import ListingContentPhoto
        from ..models.listing_details import ListingDetails
        from ..models.listing_fee import ListingFee
        from ..models.listing_hotel_type_0 import ListingHotelType0
        from ..models.listing_parent_type_0 import ListingParentType0
        from ..models.listing_policies import ListingPolicies
        from ..models.listing_pricing_settings import ListingPricingSettings
        from ..models.listing_room import ListingRoom
        from ..models.listing_rules import ListingRules
        from ..models.listing_tax import ListingTax
        from ..models.listing_units_item import ListingUnitsItem
        capabilities: dict[str, Any] | Unset = UNSET
        if not isinstance(self.capabilities, Unset):
            capabilities = self.capabilities.to_dict()

        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind.value


        parent: dict[str, Any] | None | Unset
        if isinstance(self.parent, Unset):
            parent = UNSET
        elif isinstance(self.parent, ListingParentType0):
            parent = self.parent.to_dict()
        else:
            parent = self.parent

        hotel: dict[str, Any] | None | Unset
        if isinstance(self.hotel, Unset):
            hotel = UNSET
        elif isinstance(self.hotel, ListingHotelType0):
            hotel = self.hotel.to_dict()
        else:
            hotel = self.hotel

        unit_count = self.unit_count

        units: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.units, Unset):
            units = []
            for units_item_data in self.units:
                units_item = units_item_data.to_dict()
                units.append(units_item)



        id = self.id

        name = self.name

        public_name: None | str | Unset
        if isinstance(self.public_name, Unset):
            public_name = UNSET
        else:
            public_name = self.public_name

        address: dict[str, Any] | Unset = UNSET
        if not isinstance(self.address, Unset):
            address = self.address.to_dict()

        currency: None | str | Unset
        if isinstance(self.currency, Unset):
            currency = UNSET
        else:
            currency = self.currency

        latitude: None | str | Unset
        if isinstance(self.latitude, Unset):
            latitude = UNSET
        else:
            latitude = self.latitude

        longitude: None | str | Unset
        if isinstance(self.longitude, Unset):
            longitude = UNSET
        else:
            longitude = self.longitude

        thumbnail_url: None | str | Unset
        if isinstance(self.thumbnail_url, Unset):
            thumbnail_url = UNSET
        else:
            thumbnail_url = self.thumbnail_url

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value


        channels: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.channels, Unset):
            channels = []
            for channels_item_data in self.channels:
                channels_item = channels_item_data.to_dict()
                channels.append(channels_item)



        airbnb_access: dict[str, Any] | Unset = UNSET
        if not isinstance(self.airbnb_access, Unset):
            airbnb_access = self.airbnb_access.to_dict()

        airbnb_standing: dict[str, Any] | Unset = UNSET
        if not isinstance(self.airbnb_standing, Unset):
            airbnb_standing = self.airbnb_standing.to_dict()

        amenities: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.amenities, Unset):
            amenities = []
            for amenities_item_data in self.amenities:
                amenities_item = amenities_item_data.to_dict()
                amenities.append(amenities_item)



        content: dict[str, Any] | None | Unset
        if isinstance(self.content, Unset):
            content = UNSET
        elif isinstance(self.content, ListingContent):
            content = self.content.to_dict()
        else:
            content = self.content

        details: dict[str, Any] | None | Unset
        if isinstance(self.details, Unset):
            details = UNSET
        elif isinstance(self.details, ListingDetails):
            details = self.details.to_dict()
        else:
            details = self.details

        rooms: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.rooms, Unset):
            rooms = []
            for rooms_item_data in self.rooms:
                rooms_item = rooms_item_data.to_dict()
                rooms.append(rooms_item)



        policies: dict[str, Any] | None | Unset
        if isinstance(self.policies, Unset):
            policies = UNSET
        elif isinstance(self.policies, ListingPolicies):
            policies = self.policies.to_dict()
        else:
            policies = self.policies

        rules: dict[str, Any] | None | Unset
        if isinstance(self.rules, Unset):
            rules = UNSET
        elif isinstance(self.rules, ListingRules):
            rules = self.rules.to_dict()
        else:
            rules = self.rules

        pricing: dict[str, Any] | None | Unset
        if isinstance(self.pricing, Unset):
            pricing = UNSET
        elif isinstance(self.pricing, ListingPricingSettings):
            pricing = self.pricing.to_dict()
        else:
            pricing = self.pricing

        fees: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.fees, Unset):
            fees = []
            for fees_item_data in self.fees:
                fees_item = fees_item_data.to_dict()
                fees.append(fees_item)



        taxes: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.taxes, Unset):
            taxes = []
            for taxes_item_data in self.taxes:
                taxes_item = taxes_item_data.to_dict()
                taxes.append(taxes_item)



        photos: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.photos, Unset):
            photos = []
            for photos_item_data in self.photos:
                photos_item = photos_item_data.to_dict()
                photos.append(photos_item)



        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        import_notice: dict[str, Any] | Unset = UNSET
        if not isinstance(self.import_notice, Unset):
            import_notice = self.import_notice.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if capabilities is not UNSET:
            field_dict["capabilities"] = capabilities
        if kind is not UNSET:
            field_dict["kind"] = kind
        if parent is not UNSET:
            field_dict["parent"] = parent
        if hotel is not UNSET:
            field_dict["hotel"] = hotel
        if unit_count is not UNSET:
            field_dict["unitCount"] = unit_count
        if units is not UNSET:
            field_dict["units"] = units
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if public_name is not UNSET:
            field_dict["publicName"] = public_name
        if address is not UNSET:
            field_dict["address"] = address
        if currency is not UNSET:
            field_dict["currency"] = currency
        if latitude is not UNSET:
            field_dict["latitude"] = latitude
        if longitude is not UNSET:
            field_dict["longitude"] = longitude
        if thumbnail_url is not UNSET:
            field_dict["thumbnailUrl"] = thumbnail_url
        if status is not UNSET:
            field_dict["status"] = status
        if channels is not UNSET:
            field_dict["channels"] = channels
        if airbnb_access is not UNSET:
            field_dict["airbnbAccess"] = airbnb_access
        if airbnb_standing is not UNSET:
            field_dict["airbnbStanding"] = airbnb_standing
        if amenities is not UNSET:
            field_dict["amenities"] = amenities
        if content is not UNSET:
            field_dict["content"] = content
        if details is not UNSET:
            field_dict["details"] = details
        if rooms is not UNSET:
            field_dict["rooms"] = rooms
        if policies is not UNSET:
            field_dict["policies"] = policies
        if rules is not UNSET:
            field_dict["rules"] = rules
        if pricing is not UNSET:
            field_dict["pricing"] = pricing
        if fees is not UNSET:
            field_dict["fees"] = fees
        if taxes is not UNSET:
            field_dict["taxes"] = taxes
        if photos is not UNSET:
            field_dict["photos"] = photos
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at
        if import_notice is not UNSET:
            field_dict["importNotice"] = import_notice

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.airbnb_access import AirbnbAccess
        from ..models.airbnb_listing_standing import AirbnbListingStanding
        from ..models.import_notice import ImportNotice
        from ..models.listing_address import ListingAddress
        from ..models.listing_amenity import ListingAmenity
        from ..models.listing_capabilities import ListingCapabilities
        from ..models.listing_channel import ListingChannel
        from ..models.listing_content import ListingContent
        from ..models.listing_content_photo import ListingContentPhoto
        from ..models.listing_details import ListingDetails
        from ..models.listing_fee import ListingFee
        from ..models.listing_hotel_type_0 import ListingHotelType0
        from ..models.listing_parent_type_0 import ListingParentType0
        from ..models.listing_policies import ListingPolicies
        from ..models.listing_pricing_settings import ListingPricingSettings
        from ..models.listing_room import ListingRoom
        from ..models.listing_rules import ListingRules
        from ..models.listing_tax import ListingTax
        from ..models.listing_units_item import ListingUnitsItem
        d = dict(src_dict)
        _capabilities = d.pop("capabilities", UNSET)
        capabilities: ListingCapabilities | Unset
        if isinstance(_capabilities,  Unset):
            capabilities = UNSET
        else:
            capabilities = ListingCapabilities.from_dict(_capabilities)




        _kind = d.pop("kind", UNSET)
        kind: ListingKind | Unset
        if isinstance(_kind,  Unset):
            kind = UNSET
        else:
            kind = ListingKind(_kind)




        def _parse_parent(data: object) -> ListingParentType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                parent_type_0 = ListingParentType0.from_dict(data)



                return parent_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ListingParentType0 | None | Unset, data)

        parent = _parse_parent(d.pop("parent", UNSET))


        def _parse_hotel(data: object) -> ListingHotelType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                hotel_type_0 = ListingHotelType0.from_dict(data)



                return hotel_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ListingHotelType0 | None | Unset, data)

        hotel = _parse_hotel(d.pop("hotel", UNSET))


        unit_count = d.pop("unitCount", UNSET)

        _units = d.pop("units", UNSET)
        units: list[ListingUnitsItem] | Unset = UNSET
        if _units is not UNSET:
            units = []
            for units_item_data in _units:
                units_item = ListingUnitsItem.from_dict(units_item_data)



                units.append(units_item)


        id = d.pop("id", UNSET)

        name = d.pop("name", UNSET)

        def _parse_public_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        public_name = _parse_public_name(d.pop("publicName", UNSET))


        _address = d.pop("address", UNSET)
        address: ListingAddress | Unset
        if isinstance(_address,  Unset):
            address = UNSET
        else:
            address = ListingAddress.from_dict(_address)




        def _parse_currency(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        currency = _parse_currency(d.pop("currency", UNSET))


        def _parse_latitude(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        latitude = _parse_latitude(d.pop("latitude", UNSET))


        def _parse_longitude(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        longitude = _parse_longitude(d.pop("longitude", UNSET))


        def _parse_thumbnail_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        thumbnail_url = _parse_thumbnail_url(d.pop("thumbnailUrl", UNSET))


        _status = d.pop("status", UNSET)
        status: ListingStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = ListingStatus(_status)




        _channels = d.pop("channels", UNSET)
        channels: list[ListingChannel] | Unset = UNSET
        if _channels is not UNSET:
            channels = []
            for channels_item_data in _channels:
                channels_item = ListingChannel.from_dict(channels_item_data)



                channels.append(channels_item)


        _airbnb_access = d.pop("airbnbAccess", UNSET)
        airbnb_access: AirbnbAccess | Unset
        if isinstance(_airbnb_access,  Unset):
            airbnb_access = UNSET
        else:
            airbnb_access = AirbnbAccess.from_dict(_airbnb_access)




        _airbnb_standing = d.pop("airbnbStanding", UNSET)
        airbnb_standing: AirbnbListingStanding | Unset
        if isinstance(_airbnb_standing,  Unset):
            airbnb_standing = UNSET
        else:
            airbnb_standing = AirbnbListingStanding.from_dict(_airbnb_standing)




        _amenities = d.pop("amenities", UNSET)
        amenities: list[ListingAmenity] | Unset = UNSET
        if _amenities is not UNSET:
            amenities = []
            for amenities_item_data in _amenities:
                amenities_item = ListingAmenity.from_dict(amenities_item_data)



                amenities.append(amenities_item)


        def _parse_content(data: object) -> ListingContent | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                content_type_1 = ListingContent.from_dict(data)



                return content_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ListingContent | None | Unset, data)

        content = _parse_content(d.pop("content", UNSET))


        def _parse_details(data: object) -> ListingDetails | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                details_type_1 = ListingDetails.from_dict(data)



                return details_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ListingDetails | None | Unset, data)

        details = _parse_details(d.pop("details", UNSET))


        _rooms = d.pop("rooms", UNSET)
        rooms: list[ListingRoom] | Unset = UNSET
        if _rooms is not UNSET:
            rooms = []
            for rooms_item_data in _rooms:
                rooms_item = ListingRoom.from_dict(rooms_item_data)



                rooms.append(rooms_item)


        def _parse_policies(data: object) -> ListingPolicies | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                policies_type_1 = ListingPolicies.from_dict(data)



                return policies_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ListingPolicies | None | Unset, data)

        policies = _parse_policies(d.pop("policies", UNSET))


        def _parse_rules(data: object) -> ListingRules | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                rules_type_1 = ListingRules.from_dict(data)



                return rules_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ListingRules | None | Unset, data)

        rules = _parse_rules(d.pop("rules", UNSET))


        def _parse_pricing(data: object) -> ListingPricingSettings | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                pricing_type_1 = ListingPricingSettings.from_dict(data)



                return pricing_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ListingPricingSettings | None | Unset, data)

        pricing = _parse_pricing(d.pop("pricing", UNSET))


        _fees = d.pop("fees", UNSET)
        fees: list[ListingFee] | Unset = UNSET
        if _fees is not UNSET:
            fees = []
            for fees_item_data in _fees:
                fees_item = ListingFee.from_dict(fees_item_data)



                fees.append(fees_item)


        _taxes = d.pop("taxes", UNSET)
        taxes: list[ListingTax] | Unset = UNSET
        if _taxes is not UNSET:
            taxes = []
            for taxes_item_data in _taxes:
                taxes_item = ListingTax.from_dict(taxes_item_data)



                taxes.append(taxes_item)


        _photos = d.pop("photos", UNSET)
        photos: list[ListingContentPhoto] | Unset = UNSET
        if _photos is not UNSET:
            photos = []
            for photos_item_data in _photos:
                photos_item = ListingContentPhoto.from_dict(photos_item_data)



                photos.append(photos_item)


        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = isoparse(_created_at)




        _updated_at = d.pop("updatedAt", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at,  Unset):
            updated_at = UNSET
        else:
            updated_at = isoparse(_updated_at)




        _import_notice = d.pop("importNotice", UNSET)
        import_notice: ImportNotice | Unset
        if isinstance(_import_notice,  Unset):
            import_notice = UNSET
        else:
            import_notice = ImportNotice.from_dict(_import_notice)




        get_listing_response_200 = cls(
            capabilities=capabilities,
            kind=kind,
            parent=parent,
            hotel=hotel,
            unit_count=unit_count,
            units=units,
            id=id,
            name=name,
            public_name=public_name,
            address=address,
            currency=currency,
            latitude=latitude,
            longitude=longitude,
            thumbnail_url=thumbnail_url,
            status=status,
            channels=channels,
            airbnb_access=airbnb_access,
            airbnb_standing=airbnb_standing,
            amenities=amenities,
            content=content,
            details=details,
            rooms=rooms,
            policies=policies,
            rules=rules,
            pricing=pricing,
            fees=fees,
            taxes=taxes,
            photos=photos,
            created_at=created_at,
            updated_at=updated_at,
            import_notice=import_notice,
        )


        get_listing_response_200.additional_properties = d
        return get_listing_response_200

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
