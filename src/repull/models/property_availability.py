from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.airbnb_data_freshness import AirbnbDataFreshness
  from ..models.property_availability_coverage import PropertyAvailabilityCoverage
  from ..models.property_availability_day import PropertyAvailabilityDay
  from ..models.property_availability_stored_window import PropertyAvailabilityStoredWindow





T = TypeVar("T", bound="PropertyAvailability")



@_attrs_define
class PropertyAvailability:
    """ Channel-agnostic availability calendar for a property over the requested window. `days` carries only the dates
    backed by a real calendar row; anything the calendar does not cover is reported in `coverage.missingDates` rather
    than synthesised as available.

        Attributes:
            property_id (str): Repull property id (equal to `listings.id`), emitted as a string like every other id in the
                API. Example: 12345.
            currency (str): ISO 4217 currency code for the nightly prices in `days`. Example: USD.
            days (list[PropertyAvailabilityDay]): Per-date calendar for the requested window (capped at 366 days), ordered
                ascending by date. Contains only dates we hold data for — it may be shorter than the window, or empty.
            coverage (PropertyAvailabilityCoverage): How much of the requested window we actually hold calendar data for.
                Read this before treating an absent date as bookable — absence means "no data", not "available".
            stored_window (PropertyAvailabilityStoredWindow | Unset): The first and last date Repull holds a calendar for
                this property, whatever window you asked for. Outside it nothing is stored, so an empty read there means "not
                covered", never "nothing set". (The Airbnb channel read returned this as `data.coverage`.)
            data_freshness (AirbnbDataFreshness | None | Unset): How recently the Airbnb calendar was synced into Repull's
                copy, as on every Airbnb read. `null` when the property is not on Airbnb. When this listing's calendar was never
                imported from Airbnb (for example, it was connected while unlisted on Airbnb), it reads `stale: true`, `reason:
                'never_synced'` and `lastSyncedAt: null` whatever the account's own last sync — Repull holds only the nights
                written since. Activating the listing, or `POST /v1/connections/{id}/imports` with `scope: "listings"`, imports
                the missing nights.
     """

    property_id: str
    currency: str
    days: list[PropertyAvailabilityDay]
    coverage: PropertyAvailabilityCoverage
    stored_window: PropertyAvailabilityStoredWindow | Unset = UNSET
    data_freshness: AirbnbDataFreshness | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.airbnb_data_freshness import AirbnbDataFreshness
        from ..models.property_availability_coverage import PropertyAvailabilityCoverage
        from ..models.property_availability_day import PropertyAvailabilityDay
        from ..models.property_availability_stored_window import PropertyAvailabilityStoredWindow
        property_id = self.property_id

        currency = self.currency

        days = []
        for days_item_data in self.days:
            days_item = days_item_data.to_dict()
            days.append(days_item)



        coverage = self.coverage.to_dict()

        stored_window: dict[str, Any] | Unset = UNSET
        if not isinstance(self.stored_window, Unset):
            stored_window = self.stored_window.to_dict()

        data_freshness: dict[str, Any] | None | Unset
        if isinstance(self.data_freshness, Unset):
            data_freshness = UNSET
        elif isinstance(self.data_freshness, AirbnbDataFreshness):
            data_freshness = self.data_freshness.to_dict()
        else:
            data_freshness = self.data_freshness


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "propertyId": property_id,
            "currency": currency,
            "days": days,
            "coverage": coverage,
        })
        if stored_window is not UNSET:
            field_dict["storedWindow"] = stored_window
        if data_freshness is not UNSET:
            field_dict["dataFreshness"] = data_freshness

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.airbnb_data_freshness import AirbnbDataFreshness
        from ..models.property_availability_coverage import PropertyAvailabilityCoverage
        from ..models.property_availability_day import PropertyAvailabilityDay
        from ..models.property_availability_stored_window import PropertyAvailabilityStoredWindow
        d = dict(src_dict)
        property_id = d.pop("propertyId")

        currency = d.pop("currency")

        days = []
        _days = d.pop("days")
        for days_item_data in (_days):
            days_item = PropertyAvailabilityDay.from_dict(days_item_data)



            days.append(days_item)


        coverage = PropertyAvailabilityCoverage.from_dict(d.pop("coverage"))




        _stored_window = d.pop("storedWindow", UNSET)
        stored_window: PropertyAvailabilityStoredWindow | Unset
        if isinstance(_stored_window,  Unset):
            stored_window = UNSET
        else:
            stored_window = PropertyAvailabilityStoredWindow.from_dict(_stored_window)




        def _parse_data_freshness(data: object) -> AirbnbDataFreshness | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                data_freshness_type_1 = AirbnbDataFreshness.from_dict(data)



                return data_freshness_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AirbnbDataFreshness | None | Unset, data)

        data_freshness = _parse_data_freshness(d.pop("dataFreshness", UNSET))


        property_availability = cls(
            property_id=property_id,
            currency=currency,
            days=days,
            coverage=coverage,
            stored_window=stored_window,
            data_freshness=data_freshness,
        )


        property_availability.additional_properties = d
        return property_availability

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
