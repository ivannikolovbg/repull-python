from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.vrbo_channel_availability_days_item_availability_type_type_1 import VrboChannelAvailabilityDaysItemAvailabilityTypeType1
from ..models.vrbo_channel_availability_days_item_availability_type_type_2_type_1 import VrboChannelAvailabilityDaysItemAvailabilityTypeType2Type1
from ..models.vrbo_channel_availability_days_item_availability_type_type_3_type_1 import VrboChannelAvailabilityDaysItemAvailabilityTypeType3Type1
from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
import datetime






T = TypeVar("T", bound="VrboChannelAvailabilityDaysItem")



@_attrs_define
class VrboChannelAvailabilityDaysItem:
    """ 
        Attributes:
            date (datetime.date | Unset):
            available (bool | None | Unset): Null when Vrbo did not return the bookings and blocks (`warning`).
            price (float | None | Unset):
            min_nights (int | Unset):
            available_units (int | Unset):
            max_nights (int | None | Unset): Always null: Vrbo has no per-night maximum stay.
            closed_to_arrival (bool | Unset):
            closed_to_departure (bool | Unset):
            availability_type (None | Unset | VrboChannelAvailabilityDaysItemAvailabilityTypeType1 |
                VrboChannelAvailabilityDaysItemAvailabilityTypeType2Type1 |
                VrboChannelAvailabilityDaysItemAvailabilityTypeType3Type1):
            blocked_by (None | str | Unset): `reservation`, `block` or `ical`, as Vrbo reports it.
            reservation_ref (None | str | Unset):
     """

    date: datetime.date | Unset = UNSET
    available: bool | None | Unset = UNSET
    price: float | None | Unset = UNSET
    min_nights: int | Unset = UNSET
    available_units: int | Unset = UNSET
    max_nights: int | None | Unset = UNSET
    closed_to_arrival: bool | Unset = UNSET
    closed_to_departure: bool | Unset = UNSET
    availability_type: None | Unset | VrboChannelAvailabilityDaysItemAvailabilityTypeType1 | VrboChannelAvailabilityDaysItemAvailabilityTypeType2Type1 | VrboChannelAvailabilityDaysItemAvailabilityTypeType3Type1 = UNSET
    blocked_by: None | str | Unset = UNSET
    reservation_ref: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        date: str | Unset = UNSET
        if not isinstance(self.date, Unset):
            date = self.date.isoformat()

        available: bool | None | Unset
        if isinstance(self.available, Unset):
            available = UNSET
        else:
            available = self.available

        price: float | None | Unset
        if isinstance(self.price, Unset):
            price = UNSET
        else:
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
        elif isinstance(self.availability_type, VrboChannelAvailabilityDaysItemAvailabilityTypeType1):
            availability_type = self.availability_type.value
        elif isinstance(self.availability_type, VrboChannelAvailabilityDaysItemAvailabilityTypeType2Type1):
            availability_type = self.availability_type.value
        elif isinstance(self.availability_type, VrboChannelAvailabilityDaysItemAvailabilityTypeType3Type1):
            availability_type = self.availability_type.value
        else:
            availability_type = self.availability_type

        blocked_by: None | str | Unset
        if isinstance(self.blocked_by, Unset):
            blocked_by = UNSET
        else:
            blocked_by = self.blocked_by

        reservation_ref: None | str | Unset
        if isinstance(self.reservation_ref, Unset):
            reservation_ref = UNSET
        else:
            reservation_ref = self.reservation_ref


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if date is not UNSET:
            field_dict["date"] = date
        if available is not UNSET:
            field_dict["available"] = available
        if price is not UNSET:
            field_dict["price"] = price
        if min_nights is not UNSET:
            field_dict["minNights"] = min_nights
        if available_units is not UNSET:
            field_dict["availableUnits"] = available_units
        if max_nights is not UNSET:
            field_dict["maxNights"] = max_nights
        if closed_to_arrival is not UNSET:
            field_dict["closedToArrival"] = closed_to_arrival
        if closed_to_departure is not UNSET:
            field_dict["closedToDeparture"] = closed_to_departure
        if availability_type is not UNSET:
            field_dict["availabilityType"] = availability_type
        if blocked_by is not UNSET:
            field_dict["blockedBy"] = blocked_by
        if reservation_ref is not UNSET:
            field_dict["reservationRef"] = reservation_ref

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _date = d.pop("date", UNSET)
        date: datetime.date | Unset
        if isinstance(_date,  Unset):
            date = UNSET
        else:
            date = isoparse(_date).date()




        def _parse_available(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        available = _parse_available(d.pop("available", UNSET))


        def _parse_price(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        price = _parse_price(d.pop("price", UNSET))


        min_nights = d.pop("minNights", UNSET)

        available_units = d.pop("availableUnits", UNSET)

        def _parse_max_nights(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_nights = _parse_max_nights(d.pop("maxNights", UNSET))


        closed_to_arrival = d.pop("closedToArrival", UNSET)

        closed_to_departure = d.pop("closedToDeparture", UNSET)

        def _parse_availability_type(data: object) -> None | Unset | VrboChannelAvailabilityDaysItemAvailabilityTypeType1 | VrboChannelAvailabilityDaysItemAvailabilityTypeType2Type1 | VrboChannelAvailabilityDaysItemAvailabilityTypeType3Type1:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                availability_type_type_1 = VrboChannelAvailabilityDaysItemAvailabilityTypeType1(data)



                return availability_type_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                availability_type_type_2_type_1 = VrboChannelAvailabilityDaysItemAvailabilityTypeType2Type1(data)



                return availability_type_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                availability_type_type_3_type_1 = VrboChannelAvailabilityDaysItemAvailabilityTypeType3Type1(data)



                return availability_type_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | VrboChannelAvailabilityDaysItemAvailabilityTypeType1 | VrboChannelAvailabilityDaysItemAvailabilityTypeType2Type1 | VrboChannelAvailabilityDaysItemAvailabilityTypeType3Type1, data)

        availability_type = _parse_availability_type(d.pop("availabilityType", UNSET))


        def _parse_blocked_by(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        blocked_by = _parse_blocked_by(d.pop("blockedBy", UNSET))


        def _parse_reservation_ref(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reservation_ref = _parse_reservation_ref(d.pop("reservationRef", UNSET))


        vrbo_channel_availability_days_item = cls(
            date=date,
            available=available,
            price=price,
            min_nights=min_nights,
            available_units=available_units,
            max_nights=max_nights,
            closed_to_arrival=closed_to_arrival,
            closed_to_departure=closed_to_departure,
            availability_type=availability_type,
            blocked_by=blocked_by,
            reservation_ref=reservation_ref,
        )


        vrbo_channel_availability_days_item.additional_properties = d
        return vrbo_channel_availability_days_item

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
