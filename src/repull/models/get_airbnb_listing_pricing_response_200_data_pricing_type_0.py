from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.get_airbnb_listing_pricing_response_200_data_pricing_type_0_airbnb_collected_taxes_type_0_item import GetAirbnbListingPricingResponse200DataPricingType0AirbnbCollectedTaxesType0Item
  from ..models.get_airbnb_listing_pricing_response_200_data_pricing_type_0_default_pricing_rules_type_0_item import GetAirbnbListingPricingResponse200DataPricingType0DefaultPricingRulesType0Item
  from ..models.get_airbnb_listing_pricing_response_200_data_pricing_type_0_pass_through_taxes_type_0_item import GetAirbnbListingPricingResponse200DataPricingType0PassThroughTaxesType0Item
  from ..models.get_airbnb_listing_pricing_response_200_data_pricing_type_0_standard_fees_type_0_item import GetAirbnbListingPricingResponse200DataPricingType0StandardFeesType0Item





T = TypeVar("T", bound="GetAirbnbListingPricingResponse200DataPricingType0")



@_attrs_define
class GetAirbnbListingPricingResponse200DataPricingType0:
    """ Repull's copy of the listing's Airbnb pricing settings; `null` when none is stored yet.

        Attributes:
            id (str | Unset):  Example: 4321.
            listing_airbnb_id (str | Unset): The Airbnb listing id. Example: 1234567890123456789.
            listing_currency (None | str | Unset):  Example: USD.
            default_daily_price (None | str | Unset): Decimal string, plain currency units. Example: 548.00.
            weekend_price (None | str | Unset): Decimal string, plain currency units.
            guests_included (int | None | Unset):  Example: 1.
            price_per_extra_person (None | str | Unset): Decimal string, plain currency units.
            host_fee_percent (None | str | Unset): Airbnb host service fee as a fraction (0.16 = 16%). Example: 0.16.
            guest_fee_percent (None | str | Unset):
            standard_fees (list[GetAirbnbListingPricingResponse200DataPricingType0StandardFeesType0Item] | None | Unset):
                Same list as `fees`.
            pass_through_taxes (list[GetAirbnbListingPricingResponse200DataPricingType0PassThroughTaxesType0Item] | None |
                Unset):
            pass_through_taxes_collection_type (None | str | Unset):
            default_pass_through_taxes_collection_type (None | str | Unset):
            allowed_pass_through_taxes_collection_types (list[str] | None | Unset):
            default_pricing_rules (list[GetAirbnbListingPricingResponse200DataPricingType0DefaultPricingRulesType0Item] |
                None | Unset):
            airbnb_collected_taxes (list[GetAirbnbListingPricingResponse200DataPricingType0AirbnbCollectedTaxesType0Item] |
                None | Unset):
            created_at (datetime.datetime | None | Unset):
            updated_at (datetime.datetime | None | Unset):
     """

    id: str | Unset = UNSET
    listing_airbnb_id: str | Unset = UNSET
    listing_currency: None | str | Unset = UNSET
    default_daily_price: None | str | Unset = UNSET
    weekend_price: None | str | Unset = UNSET
    guests_included: int | None | Unset = UNSET
    price_per_extra_person: None | str | Unset = UNSET
    host_fee_percent: None | str | Unset = UNSET
    guest_fee_percent: None | str | Unset = UNSET
    standard_fees: list[GetAirbnbListingPricingResponse200DataPricingType0StandardFeesType0Item] | None | Unset = UNSET
    pass_through_taxes: list[GetAirbnbListingPricingResponse200DataPricingType0PassThroughTaxesType0Item] | None | Unset = UNSET
    pass_through_taxes_collection_type: None | str | Unset = UNSET
    default_pass_through_taxes_collection_type: None | str | Unset = UNSET
    allowed_pass_through_taxes_collection_types: list[str] | None | Unset = UNSET
    default_pricing_rules: list[GetAirbnbListingPricingResponse200DataPricingType0DefaultPricingRulesType0Item] | None | Unset = UNSET
    airbnb_collected_taxes: list[GetAirbnbListingPricingResponse200DataPricingType0AirbnbCollectedTaxesType0Item] | None | Unset = UNSET
    created_at: datetime.datetime | None | Unset = UNSET
    updated_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_airbnb_listing_pricing_response_200_data_pricing_type_0_airbnb_collected_taxes_type_0_item import GetAirbnbListingPricingResponse200DataPricingType0AirbnbCollectedTaxesType0Item
        from ..models.get_airbnb_listing_pricing_response_200_data_pricing_type_0_default_pricing_rules_type_0_item import GetAirbnbListingPricingResponse200DataPricingType0DefaultPricingRulesType0Item
        from ..models.get_airbnb_listing_pricing_response_200_data_pricing_type_0_pass_through_taxes_type_0_item import GetAirbnbListingPricingResponse200DataPricingType0PassThroughTaxesType0Item
        from ..models.get_airbnb_listing_pricing_response_200_data_pricing_type_0_standard_fees_type_0_item import GetAirbnbListingPricingResponse200DataPricingType0StandardFeesType0Item
        id = self.id

        listing_airbnb_id = self.listing_airbnb_id

        listing_currency: None | str | Unset
        if isinstance(self.listing_currency, Unset):
            listing_currency = UNSET
        else:
            listing_currency = self.listing_currency

        default_daily_price: None | str | Unset
        if isinstance(self.default_daily_price, Unset):
            default_daily_price = UNSET
        else:
            default_daily_price = self.default_daily_price

        weekend_price: None | str | Unset
        if isinstance(self.weekend_price, Unset):
            weekend_price = UNSET
        else:
            weekend_price = self.weekend_price

        guests_included: int | None | Unset
        if isinstance(self.guests_included, Unset):
            guests_included = UNSET
        else:
            guests_included = self.guests_included

        price_per_extra_person: None | str | Unset
        if isinstance(self.price_per_extra_person, Unset):
            price_per_extra_person = UNSET
        else:
            price_per_extra_person = self.price_per_extra_person

        host_fee_percent: None | str | Unset
        if isinstance(self.host_fee_percent, Unset):
            host_fee_percent = UNSET
        else:
            host_fee_percent = self.host_fee_percent

        guest_fee_percent: None | str | Unset
        if isinstance(self.guest_fee_percent, Unset):
            guest_fee_percent = UNSET
        else:
            guest_fee_percent = self.guest_fee_percent

        standard_fees: list[dict[str, Any]] | None | Unset
        if isinstance(self.standard_fees, Unset):
            standard_fees = UNSET
        elif isinstance(self.standard_fees, list):
            standard_fees = []
            for standard_fees_type_0_item_data in self.standard_fees:
                standard_fees_type_0_item = standard_fees_type_0_item_data.to_dict()
                standard_fees.append(standard_fees_type_0_item)


        else:
            standard_fees = self.standard_fees

        pass_through_taxes: list[dict[str, Any]] | None | Unset
        if isinstance(self.pass_through_taxes, Unset):
            pass_through_taxes = UNSET
        elif isinstance(self.pass_through_taxes, list):
            pass_through_taxes = []
            for pass_through_taxes_type_0_item_data in self.pass_through_taxes:
                pass_through_taxes_type_0_item = pass_through_taxes_type_0_item_data.to_dict()
                pass_through_taxes.append(pass_through_taxes_type_0_item)


        else:
            pass_through_taxes = self.pass_through_taxes

        pass_through_taxes_collection_type: None | str | Unset
        if isinstance(self.pass_through_taxes_collection_type, Unset):
            pass_through_taxes_collection_type = UNSET
        else:
            pass_through_taxes_collection_type = self.pass_through_taxes_collection_type

        default_pass_through_taxes_collection_type: None | str | Unset
        if isinstance(self.default_pass_through_taxes_collection_type, Unset):
            default_pass_through_taxes_collection_type = UNSET
        else:
            default_pass_through_taxes_collection_type = self.default_pass_through_taxes_collection_type

        allowed_pass_through_taxes_collection_types: list[str] | None | Unset
        if isinstance(self.allowed_pass_through_taxes_collection_types, Unset):
            allowed_pass_through_taxes_collection_types = UNSET
        elif isinstance(self.allowed_pass_through_taxes_collection_types, list):
            allowed_pass_through_taxes_collection_types = self.allowed_pass_through_taxes_collection_types


        else:
            allowed_pass_through_taxes_collection_types = self.allowed_pass_through_taxes_collection_types

        default_pricing_rules: list[dict[str, Any]] | None | Unset
        if isinstance(self.default_pricing_rules, Unset):
            default_pricing_rules = UNSET
        elif isinstance(self.default_pricing_rules, list):
            default_pricing_rules = []
            for default_pricing_rules_type_0_item_data in self.default_pricing_rules:
                default_pricing_rules_type_0_item = default_pricing_rules_type_0_item_data.to_dict()
                default_pricing_rules.append(default_pricing_rules_type_0_item)


        else:
            default_pricing_rules = self.default_pricing_rules

        airbnb_collected_taxes: list[dict[str, Any]] | None | Unset
        if isinstance(self.airbnb_collected_taxes, Unset):
            airbnb_collected_taxes = UNSET
        elif isinstance(self.airbnb_collected_taxes, list):
            airbnb_collected_taxes = []
            for airbnb_collected_taxes_type_0_item_data in self.airbnb_collected_taxes:
                airbnb_collected_taxes_type_0_item = airbnb_collected_taxes_type_0_item_data.to_dict()
                airbnb_collected_taxes.append(airbnb_collected_taxes_type_0_item)


        else:
            airbnb_collected_taxes = self.airbnb_collected_taxes

        created_at: None | str | Unset
        if isinstance(self.created_at, Unset):
            created_at = UNSET
        elif isinstance(self.created_at, datetime.datetime):
            created_at = self.created_at.isoformat()
        else:
            created_at = self.created_at

        updated_at: None | str | Unset
        if isinstance(self.updated_at, Unset):
            updated_at = UNSET
        elif isinstance(self.updated_at, datetime.datetime):
            updated_at = self.updated_at.isoformat()
        else:
            updated_at = self.updated_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if listing_airbnb_id is not UNSET:
            field_dict["listingAirbnbId"] = listing_airbnb_id
        if listing_currency is not UNSET:
            field_dict["listingCurrency"] = listing_currency
        if default_daily_price is not UNSET:
            field_dict["defaultDailyPrice"] = default_daily_price
        if weekend_price is not UNSET:
            field_dict["weekendPrice"] = weekend_price
        if guests_included is not UNSET:
            field_dict["guestsIncluded"] = guests_included
        if price_per_extra_person is not UNSET:
            field_dict["pricePerExtraPerson"] = price_per_extra_person
        if host_fee_percent is not UNSET:
            field_dict["hostFeePercent"] = host_fee_percent
        if guest_fee_percent is not UNSET:
            field_dict["guestFeePercent"] = guest_fee_percent
        if standard_fees is not UNSET:
            field_dict["standardFees"] = standard_fees
        if pass_through_taxes is not UNSET:
            field_dict["passThroughTaxes"] = pass_through_taxes
        if pass_through_taxes_collection_type is not UNSET:
            field_dict["passThroughTaxesCollectionType"] = pass_through_taxes_collection_type
        if default_pass_through_taxes_collection_type is not UNSET:
            field_dict["defaultPassThroughTaxesCollectionType"] = default_pass_through_taxes_collection_type
        if allowed_pass_through_taxes_collection_types is not UNSET:
            field_dict["allowedPassThroughTaxesCollectionTypes"] = allowed_pass_through_taxes_collection_types
        if default_pricing_rules is not UNSET:
            field_dict["defaultPricingRules"] = default_pricing_rules
        if airbnb_collected_taxes is not UNSET:
            field_dict["airbnbCollectedTaxes"] = airbnb_collected_taxes
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_airbnb_listing_pricing_response_200_data_pricing_type_0_airbnb_collected_taxes_type_0_item import GetAirbnbListingPricingResponse200DataPricingType0AirbnbCollectedTaxesType0Item
        from ..models.get_airbnb_listing_pricing_response_200_data_pricing_type_0_default_pricing_rules_type_0_item import GetAirbnbListingPricingResponse200DataPricingType0DefaultPricingRulesType0Item
        from ..models.get_airbnb_listing_pricing_response_200_data_pricing_type_0_pass_through_taxes_type_0_item import GetAirbnbListingPricingResponse200DataPricingType0PassThroughTaxesType0Item
        from ..models.get_airbnb_listing_pricing_response_200_data_pricing_type_0_standard_fees_type_0_item import GetAirbnbListingPricingResponse200DataPricingType0StandardFeesType0Item
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        listing_airbnb_id = d.pop("listingAirbnbId", UNSET)

        def _parse_listing_currency(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        listing_currency = _parse_listing_currency(d.pop("listingCurrency", UNSET))


        def _parse_default_daily_price(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        default_daily_price = _parse_default_daily_price(d.pop("defaultDailyPrice", UNSET))


        def _parse_weekend_price(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        weekend_price = _parse_weekend_price(d.pop("weekendPrice", UNSET))


        def _parse_guests_included(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        guests_included = _parse_guests_included(d.pop("guestsIncluded", UNSET))


        def _parse_price_per_extra_person(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        price_per_extra_person = _parse_price_per_extra_person(d.pop("pricePerExtraPerson", UNSET))


        def _parse_host_fee_percent(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        host_fee_percent = _parse_host_fee_percent(d.pop("hostFeePercent", UNSET))


        def _parse_guest_fee_percent(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        guest_fee_percent = _parse_guest_fee_percent(d.pop("guestFeePercent", UNSET))


        def _parse_standard_fees(data: object) -> list[GetAirbnbListingPricingResponse200DataPricingType0StandardFeesType0Item] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                standard_fees_type_0 = []
                _standard_fees_type_0 = data
                for standard_fees_type_0_item_data in (_standard_fees_type_0):
                    standard_fees_type_0_item = GetAirbnbListingPricingResponse200DataPricingType0StandardFeesType0Item.from_dict(standard_fees_type_0_item_data)



                    standard_fees_type_0.append(standard_fees_type_0_item)

                return standard_fees_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[GetAirbnbListingPricingResponse200DataPricingType0StandardFeesType0Item] | None | Unset, data)

        standard_fees = _parse_standard_fees(d.pop("standardFees", UNSET))


        def _parse_pass_through_taxes(data: object) -> list[GetAirbnbListingPricingResponse200DataPricingType0PassThroughTaxesType0Item] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                pass_through_taxes_type_0 = []
                _pass_through_taxes_type_0 = data
                for pass_through_taxes_type_0_item_data in (_pass_through_taxes_type_0):
                    pass_through_taxes_type_0_item = GetAirbnbListingPricingResponse200DataPricingType0PassThroughTaxesType0Item.from_dict(pass_through_taxes_type_0_item_data)



                    pass_through_taxes_type_0.append(pass_through_taxes_type_0_item)

                return pass_through_taxes_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[GetAirbnbListingPricingResponse200DataPricingType0PassThroughTaxesType0Item] | None | Unset, data)

        pass_through_taxes = _parse_pass_through_taxes(d.pop("passThroughTaxes", UNSET))


        def _parse_pass_through_taxes_collection_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pass_through_taxes_collection_type = _parse_pass_through_taxes_collection_type(d.pop("passThroughTaxesCollectionType", UNSET))


        def _parse_default_pass_through_taxes_collection_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        default_pass_through_taxes_collection_type = _parse_default_pass_through_taxes_collection_type(d.pop("defaultPassThroughTaxesCollectionType", UNSET))


        def _parse_allowed_pass_through_taxes_collection_types(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                allowed_pass_through_taxes_collection_types_type_0 = cast(list[str], data)

                return allowed_pass_through_taxes_collection_types_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        allowed_pass_through_taxes_collection_types = _parse_allowed_pass_through_taxes_collection_types(d.pop("allowedPassThroughTaxesCollectionTypes", UNSET))


        def _parse_default_pricing_rules(data: object) -> list[GetAirbnbListingPricingResponse200DataPricingType0DefaultPricingRulesType0Item] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                default_pricing_rules_type_0 = []
                _default_pricing_rules_type_0 = data
                for default_pricing_rules_type_0_item_data in (_default_pricing_rules_type_0):
                    default_pricing_rules_type_0_item = GetAirbnbListingPricingResponse200DataPricingType0DefaultPricingRulesType0Item.from_dict(default_pricing_rules_type_0_item_data)



                    default_pricing_rules_type_0.append(default_pricing_rules_type_0_item)

                return default_pricing_rules_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[GetAirbnbListingPricingResponse200DataPricingType0DefaultPricingRulesType0Item] | None | Unset, data)

        default_pricing_rules = _parse_default_pricing_rules(d.pop("defaultPricingRules", UNSET))


        def _parse_airbnb_collected_taxes(data: object) -> list[GetAirbnbListingPricingResponse200DataPricingType0AirbnbCollectedTaxesType0Item] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                airbnb_collected_taxes_type_0 = []
                _airbnb_collected_taxes_type_0 = data
                for airbnb_collected_taxes_type_0_item_data in (_airbnb_collected_taxes_type_0):
                    airbnb_collected_taxes_type_0_item = GetAirbnbListingPricingResponse200DataPricingType0AirbnbCollectedTaxesType0Item.from_dict(airbnb_collected_taxes_type_0_item_data)



                    airbnb_collected_taxes_type_0.append(airbnb_collected_taxes_type_0_item)

                return airbnb_collected_taxes_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[GetAirbnbListingPricingResponse200DataPricingType0AirbnbCollectedTaxesType0Item] | None | Unset, data)

        airbnb_collected_taxes = _parse_airbnb_collected_taxes(d.pop("airbnbCollectedTaxes", UNSET))


        def _parse_created_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                created_at_type_0 = isoparse(data)



                return created_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        created_at = _parse_created_at(d.pop("createdAt", UNSET))


        def _parse_updated_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                updated_at_type_0 = isoparse(data)



                return updated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        updated_at = _parse_updated_at(d.pop("updatedAt", UNSET))


        get_airbnb_listing_pricing_response_200_data_pricing_type_0 = cls(
            id=id,
            listing_airbnb_id=listing_airbnb_id,
            listing_currency=listing_currency,
            default_daily_price=default_daily_price,
            weekend_price=weekend_price,
            guests_included=guests_included,
            price_per_extra_person=price_per_extra_person,
            host_fee_percent=host_fee_percent,
            guest_fee_percent=guest_fee_percent,
            standard_fees=standard_fees,
            pass_through_taxes=pass_through_taxes,
            pass_through_taxes_collection_type=pass_through_taxes_collection_type,
            default_pass_through_taxes_collection_type=default_pass_through_taxes_collection_type,
            allowed_pass_through_taxes_collection_types=allowed_pass_through_taxes_collection_types,
            default_pricing_rules=default_pricing_rules,
            airbnb_collected_taxes=airbnb_collected_taxes,
            created_at=created_at,
            updated_at=updated_at,
        )


        get_airbnb_listing_pricing_response_200_data_pricing_type_0.additional_properties = d
        return get_airbnb_listing_pricing_response_200_data_pricing_type_0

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
