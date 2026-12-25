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
  from ..models.channel_closure import ChannelClosure
  from ..models.property_availability_unit import PropertyAvailabilityUnit





T = TypeVar("T", bound="PropertyAvailabilityDay")



@_attrs_define
class PropertyAvailabilityDay:
    """ One calendar day in the availability window.

        Attributes:
            date (datetime.date): The calendar date, ISO `YYYY-MM-DD`. Example: 2026-09-01.
            available (bool): Whether the property is bookable on this date. `false` when the calendar marks the date booked
                or blocked. Only dates we actually hold a calendar row for appear in `days`, so this is never a guess — a date
                with no data is listed in `coverage.missingDates` instead.
            price (float): Nightly price for this date in the property currency. Falls back to the property's default
                nightly price when the calendar row itself carries no price. Example: 245.
            min_nights (int): Minimum-stay requirement for a stay starting on this date. Falls back to the listing-level
                default min-nights when the calendar row carries none. Example: 2.
            available_units (int): Units still sellable that night. 1 or 0 for a single home. For a listing with units (a
                Mews or Cloudbeds room type, a Guesty multi-unit listing, a Booking.com or Airbnb multi-unit listing) the units
                left, e.g. 3 of 5 — see `GET /v1/listings/{id}/units`. `available` is false whenever this is 0. Example: 1.
            max_nights (int | None | Unset): Longest stay allowed starting on this date; null when none is set. Example: 30.
            closed_to_arrival (bool | Unset): No arrival on this date.
            closed_to_departure (bool | Unset): No departure on this date.
            availability_type (None | str | Unset): Why the night is or isn't bookable: `available`, `booked` (a reservation
                holds it) or `blocked` (closed by the host or a rule). Null when not stored. Example: booked.
            notes (None | str | Unset): The host's note on the night (Airbnb calendar notes). Null when none.
            full_stay_required (bool | Unset): The calendar's full-stay-required flag on this night, as stored (the Airbnb
                channel read returned it inside `restrictions`). `false` when not set.
            units (list[PropertyAvailabilityUnit] | Unset): Only on a listing with units (a Mews or Cloudbeds room type, a
                Guesty multi-unit listing): each active unit and whether it is free that night. A unit is taken when a stay is
                on it, a room block covers it, or (for a unit that is a listing of its own) its own calendar is closed. Ids are
                the listing's `units[].id` and a reservation's `unit.id`. Example: [{'id': 'unit_a', 'available': True}, {'id':
                'unit_b', 'available': False}].
            channel_closures (list[ChannelClosure] | Unset): Only on nights closed on some channels while staying open on
                others: one entry per channel the night is closed on. Today: the night is held for Airbnb by Optimize for Airbnb
                (`reason: airbnb_exclusive`) — it sells on Airbnb only, and is closed on every other connected channel until
                `until`, the last day of the booking period. After that the night reopens there if it is still free. Absent on
                every other night. See https://repull.dev/docs/channels/airbnb-optimize. Example: [{'channel': 'booking',
                'reason': 'airbnb_exclusive', 'until': '2026-09-30'}].
     """

    date: datetime.date
    available: bool
    price: float
    min_nights: int
    available_units: int
    max_nights: int | None | Unset = UNSET
    closed_to_arrival: bool | Unset = UNSET
    closed_to_departure: bool | Unset = UNSET
    availability_type: None | str | Unset = UNSET
    notes: None | str | Unset = UNSET
    full_stay_required: bool | Unset = UNSET
    units: list[PropertyAvailabilityUnit] | Unset = UNSET
    channel_closures: list[ChannelClosure] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.channel_closure import ChannelClosure
        from ..models.property_availability_unit import PropertyAvailabilityUnit
        date = self.date.isoformat()

        available = self.available

        price = self.price

        min_nights = self.min_nights

        available_units = self.available_units

        max_nights: int | None | Unset
        if isinstance(self.max_nights, Unset):
            max_nights = UNSET
        else:
            max_nights = self.max_nights

        closed_to_arrival = self.closed_to_arrival

        closed_to_departure = self.closed_to_departure

        availability_type: None | str | Unset
        if isinstance(self.availability_type, Unset):
            availability_type = UNSET
        else:
            availability_type = self.availability_type

        notes: None | str | Unset
        if isinstance(self.notes, Unset):
            notes = UNSET
        else:
            notes = self.notes

        full_stay_required = self.full_stay_required

        units: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.units, Unset):
            units = []
            for units_item_data in self.units:
                units_item = units_item_data.to_dict()
                units.append(units_item)



        channel_closures: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.channel_closures, Unset):
            channel_closures = []
            for channel_closures_item_data in self.channel_closures:
                channel_closures_item = channel_closures_item_data.to_dict()
                channel_closures.append(channel_closures_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "date": date,
            "available": available,
            "price": price,
            "minNights": min_nights,
            "availableUnits": available_units,
        })
        if max_nights is not UNSET:
            field_dict["maxNights"] = max_nights
        if closed_to_arrival is not UNSET:
            field_dict["closedToArrival"] = closed_to_arrival
        if closed_to_departure is not UNSET:
            field_dict["closedToDeparture"] = closed_to_departure
        if availability_type is not UNSET:
            field_dict["availabilityType"] = availability_type
        if notes is not UNSET:
            field_dict["notes"] = notes
        if full_stay_required is not UNSET:
            field_dict["fullStayRequired"] = full_stay_required
        if units is not UNSET:
            field_dict["units"] = units
        if channel_closures is not UNSET:
            field_dict["channelClosures"] = channel_closures

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.channel_closure import ChannelClosure
        from ..models.property_availability_unit import PropertyAvailabilityUnit
        d = dict(src_dict)
        date = isoparse(d.pop("date")).date()




        available = d.pop("available")

        price = d.pop("price")

        min_nights = d.pop("minNights")

        available_units = d.pop("availableUnits")

        def _parse_max_nights(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_nights = _parse_max_nights(d.pop("maxNights", UNSET))


        closed_to_arrival = d.pop("closedToArrival", UNSET)

        closed_to_departure = d.pop("closedToDeparture", UNSET)

        def _parse_availability_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        availability_type = _parse_availability_type(d.pop("availabilityType", UNSET))


        def _parse_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notes = _parse_notes(d.pop("notes", UNSET))


        full_stay_required = d.pop("fullStayRequired", UNSET)

        _units = d.pop("units", UNSET)
        units: list[PropertyAvailabilityUnit] | Unset = UNSET
        if _units is not UNSET:
            units = []
            for units_item_data in _units:
                units_item = PropertyAvailabilityUnit.from_dict(units_item_data)



                units.append(units_item)


        _channel_closures = d.pop("channelClosures", UNSET)
        channel_closures: list[ChannelClosure] | Unset = UNSET
        if _channel_closures is not UNSET:
            channel_closures = []
            for channel_closures_item_data in _channel_closures:
                channel_closures_item = ChannelClosure.from_dict(channel_closures_item_data)



                channel_closures.append(channel_closures_item)


        property_availability_day = cls(
            date=date,
            available=available,
            price=price,
            min_nights=min_nights,
            available_units=available_units,
            max_nights=max_nights,
            closed_to_arrival=closed_to_arrival,
            closed_to_departure=closed_to_departure,
            availability_type=availability_type,
            notes=notes,
            full_stay_required=full_stay_required,
            units=units,
            channel_closures=channel_closures,
        )


        property_availability_day.additional_properties = d
        return property_availability_day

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
