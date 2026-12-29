from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.property_status import PropertyStatus
from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.airbnb_listing_standing import AirbnbListingStanding
  from ..models.import_notice import ImportNotice
  from ..models.listing_amenity import ListingAmenity
  from ..models.postal_address import PostalAddress
  from ..models.record_account_type_0 import RecordAccountType0





T = TypeVar("T", bound="GetPropertyResponse200")



@_attrs_define
class GetPropertyResponse200:
    """ 
        Attributes:
            airbnb_standing (AirbnbListingStanding | Unset): The listing's standing on Airbnb: Guest Favorite, its quality
                score, and whether its primary host is a Superhost — as Airbnb last reported them, kept current on import,
                refresh (`POST /v1/listings/{id}/pull/airbnb`) and Airbnb's listing webhook. A value Airbnb has not given is
                `null` (unknown), never `false`. Filter on it with `?guest_favorite=true|false` on `GET /v1/listings` and `GET
                /v1/properties`.
            accounts (list[None | RecordAccountType0] | Unset): The connected account the property belongs to on each
                channel it is on. List endpoint.
            id (str | Unset): Internal Repull property ID. Equal to the listing id (`listings.id`); the same integer is used
                as `listingId` on reservations and `propertyId` on availability.
            name (str | Unset): Property name — the host's internal nickname. Example: Oceanview Suite #3.
            public_name (None | str | Unset): The title guests see on the channel (e.g. the Airbnb listing title). `name` is
                the host's internal nickname for the listing; show `publicName` in anything a guest or end user reads. Present
                on inactive rows too. Example: Centre Oxford bright single room D.
            address (None | str | Unset): Street line only, as stored on the listing — no unit, state or postal code. Kept
                for existing integrations; read `addressDetails` for the full postal address. Example: 2700 Northwest 2nd
                Avenue.
            city (None | str | Unset): City as stored on the listing. Kept for existing integrations; `addressDetails.city`
                is the resolved city. Example: Miami.
            address_details (PostalAddress | Unset): The full postal address, unit included. Returned on every active row of
                `GET /v1/properties`, `GET /v1/properties/{id}`, `GET /v1/listings` and `GET /v1/listings/{id}` (on listings,
                these fields sit inside `address`). Each part is read from the listing first, then from the connected channels
                (Airbnb, Vrbo, Booking.com), so `line2` carries the apartment or unit number that tells units in the same
                building apart. A part nobody has stored is `null`. Reservations use the same shape for the guest's own address
                (`primaryGuest.address`).
            latitude (None | str | Unset): Detail endpoint only. Decimal degrees, as a string. Example: 25.7617.
            longitude (None | str | Unset): Detail endpoint only. Decimal degrees, as a string. Example: -80.1918.
            currency (None | str | Unset): ISO 4217 currency code for this property's pricing. Example: USD.
            status (PropertyStatus | Unset): Derived from `listings.active`.
            lifecycle_status (None | str | Unset): The listing's lifecycle state (e.g. `live`, `draft`, `archived`).
            created_at (datetime.datetime | Unset): When the property was created. Detail endpoint only.
            updated_at (datetime.datetime | Unset): Last time this property record changed. Feed the newest value you have
                seen back as `?updated_since=` to poll for changes only. List endpoint (`GET /v1/properties`) only.
            channels (list[str] | Unset): OTAs/channels this property is actively published on, as channel-name strings
                (e.g. `airbnb`, `booking`, `vrbo`). Empty array when the property has no active channel links. List endpoint
                (`GET /v1/properties`) only. Example: ['airbnb', 'booking'].
            amenities (list[ListingAmenity] | Unset): Amenity rows for the property. Detail endpoint only, and **only
                present when the caller passes `?include=amenities`.** Empty array (`[]`) when the property has no amenity rows.
            import_notice (ImportNotice | Unset): Added to the body of every data read (reservations, conversations and
                messages, listings and properties, calendar, transactions and payouts, reviews, guests, inquiries, summaries —
                unified and per channel) while an import of a connected account in scope is still running: the first import
                after connecting, a room mapping or a reconnect. Lists, totals and counts in that response are not final — an
                item not imported yet is missing, not absent. A per-channel read is in scope of that channel's imports, and
                `?account_id=` narrows it to that account. The same response's `dataFreshness` says `reason: "importing"`. It
                disappears once the import completes (the `account.import.completed` webhook) or fails. Tell the user the import
                is still running; never present missing items as empty or totals as final.
     """

    airbnb_standing: AirbnbListingStanding | Unset = UNSET
    accounts: list[None | RecordAccountType0] | Unset = UNSET
    id: str | Unset = UNSET
    name: str | Unset = UNSET
    public_name: None | str | Unset = UNSET
    address: None | str | Unset = UNSET
    city: None | str | Unset = UNSET
    address_details: PostalAddress | Unset = UNSET
    latitude: None | str | Unset = UNSET
    longitude: None | str | Unset = UNSET
    currency: None | str | Unset = UNSET
    status: PropertyStatus | Unset = UNSET
    lifecycle_status: None | str | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    channels: list[str] | Unset = UNSET
    amenities: list[ListingAmenity] | Unset = UNSET
    import_notice: ImportNotice | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.airbnb_listing_standing import AirbnbListingStanding
        from ..models.import_notice import ImportNotice
        from ..models.listing_amenity import ListingAmenity
        from ..models.postal_address import PostalAddress
        from ..models.record_account_type_0 import RecordAccountType0
        airbnb_standing: dict[str, Any] | Unset = UNSET
        if not isinstance(self.airbnb_standing, Unset):
            airbnb_standing = self.airbnb_standing.to_dict()

        accounts: list[dict[str, Any] | None] | Unset = UNSET
        if not isinstance(self.accounts, Unset):
            accounts = []
            for accounts_item_data in self.accounts:
                accounts_item: dict[str, Any] | None
                if isinstance(accounts_item_data, RecordAccountType0):
                    accounts_item = accounts_item_data.to_dict()
                else:
                    accounts_item = accounts_item_data
                accounts.append(accounts_item)



        id = self.id

        name = self.name

        public_name: None | str | Unset
        if isinstance(self.public_name, Unset):
            public_name = UNSET
        else:
            public_name = self.public_name

        address: None | str | Unset
        if isinstance(self.address, Unset):
            address = UNSET
        else:
            address = self.address

        city: None | str | Unset
        if isinstance(self.city, Unset):
            city = UNSET
        else:
            city = self.city

        address_details: dict[str, Any] | Unset = UNSET
        if not isinstance(self.address_details, Unset):
            address_details = self.address_details.to_dict()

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

        currency: None | str | Unset
        if isinstance(self.currency, Unset):
            currency = UNSET
        else:
            currency = self.currency

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value


        lifecycle_status: None | str | Unset
        if isinstance(self.lifecycle_status, Unset):
            lifecycle_status = UNSET
        else:
            lifecycle_status = self.lifecycle_status

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        channels: list[str] | Unset = UNSET
        if not isinstance(self.channels, Unset):
            channels = self.channels



        amenities: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.amenities, Unset):
            amenities = []
            for amenities_item_data in self.amenities:
                amenities_item = amenities_item_data.to_dict()
                amenities.append(amenities_item)



        import_notice: dict[str, Any] | Unset = UNSET
        if not isinstance(self.import_notice, Unset):
            import_notice = self.import_notice.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if airbnb_standing is not UNSET:
            field_dict["airbnbStanding"] = airbnb_standing
        if accounts is not UNSET:
            field_dict["accounts"] = accounts
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if public_name is not UNSET:
            field_dict["publicName"] = public_name
        if address is not UNSET:
            field_dict["address"] = address
        if city is not UNSET:
            field_dict["city"] = city
        if address_details is not UNSET:
            field_dict["addressDetails"] = address_details
        if latitude is not UNSET:
            field_dict["latitude"] = latitude
        if longitude is not UNSET:
            field_dict["longitude"] = longitude
        if currency is not UNSET:
            field_dict["currency"] = currency
        if status is not UNSET:
            field_dict["status"] = status
        if lifecycle_status is not UNSET:
            field_dict["lifecycleStatus"] = lifecycle_status
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at
        if channels is not UNSET:
            field_dict["channels"] = channels
        if amenities is not UNSET:
            field_dict["amenities"] = amenities
        if import_notice is not UNSET:
            field_dict["importNotice"] = import_notice

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.airbnb_listing_standing import AirbnbListingStanding
        from ..models.import_notice import ImportNotice
        from ..models.listing_amenity import ListingAmenity
        from ..models.postal_address import PostalAddress
        from ..models.record_account_type_0 import RecordAccountType0
        d = dict(src_dict)
        _airbnb_standing = d.pop("airbnbStanding", UNSET)
        airbnb_standing: AirbnbListingStanding | Unset
        if isinstance(_airbnb_standing,  Unset):
            airbnb_standing = UNSET
        else:
            airbnb_standing = AirbnbListingStanding.from_dict(_airbnb_standing)




        _accounts = d.pop("accounts", UNSET)
        accounts: list[None | RecordAccountType0] | Unset = UNSET
        if _accounts is not UNSET:
            accounts = []
            for accounts_item_data in _accounts:
                def _parse_accounts_item(data: object) -> None | RecordAccountType0:
                    if data is None:
                        return data
                    try:
                        if not isinstance(data, dict):
                            raise TypeError()
                        componentsschemas_record_account_type_0 = RecordAccountType0.from_dict(data)



                        return componentsschemas_record_account_type_0
                    except (TypeError, ValueError, AttributeError, KeyError):
                        pass
                    return cast(None | RecordAccountType0, data)

                accounts_item = _parse_accounts_item(accounts_item_data)

                accounts.append(accounts_item)


        id = d.pop("id", UNSET)

        name = d.pop("name", UNSET)

        def _parse_public_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        public_name = _parse_public_name(d.pop("publicName", UNSET))


        def _parse_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        address = _parse_address(d.pop("address", UNSET))


        def _parse_city(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        city = _parse_city(d.pop("city", UNSET))


        _address_details = d.pop("addressDetails", UNSET)
        address_details: PostalAddress | Unset
        if isinstance(_address_details,  Unset):
            address_details = UNSET
        else:
            address_details = PostalAddress.from_dict(_address_details)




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


        def _parse_currency(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        currency = _parse_currency(d.pop("currency", UNSET))


        _status = d.pop("status", UNSET)
        status: PropertyStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = PropertyStatus(_status)




        def _parse_lifecycle_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        lifecycle_status = _parse_lifecycle_status(d.pop("lifecycleStatus", UNSET))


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




        channels = cast(list[str], d.pop("channels", UNSET))


        _amenities = d.pop("amenities", UNSET)
        amenities: list[ListingAmenity] | Unset = UNSET
        if _amenities is not UNSET:
            amenities = []
            for amenities_item_data in _amenities:
                amenities_item = ListingAmenity.from_dict(amenities_item_data)



                amenities.append(amenities_item)


        _import_notice = d.pop("importNotice", UNSET)
        import_notice: ImportNotice | Unset
        if isinstance(_import_notice,  Unset):
            import_notice = UNSET
        else:
            import_notice = ImportNotice.from_dict(_import_notice)




        get_property_response_200 = cls(
            airbnb_standing=airbnb_standing,
            accounts=accounts,
            id=id,
            name=name,
            public_name=public_name,
            address=address,
            city=city,
            address_details=address_details,
            latitude=latitude,
            longitude=longitude,
            currency=currency,
            status=status,
            lifecycle_status=lifecycle_status,
            created_at=created_at,
            updated_at=updated_at,
            channels=channels,
            amenities=amenities,
            import_notice=import_notice,
        )


        get_property_response_200.additional_properties = d
        return get_property_response_200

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
