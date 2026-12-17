from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.update_availability_airbnb_only_availability_write_operations_item_busy_subtype import UpdateAvailabilityAirbnbOnlyAvailabilityWriteOperationsItemBusySubtype
from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
import datetime






T = TypeVar("T", bound="UpdateAvailabilityAirbnbOnlyAvailabilityWriteOperationsItem")



@_attrs_define
class UpdateAvailabilityAirbnbOnlyAvailabilityWriteOperationsItem:
    """ One change to Airbnb's calendar: its dates (`dates`, or `startDate` + `endDate`) and at least one value.

        Attributes:
            dates (list[str] | Unset): ISO dates, or inclusive ranges `YYYY-MM-DD:YYYY-MM-DD`.
            start_date (datetime.date | Unset):
            end_date (datetime.date | Unset): Inclusive.
            available (bool | Unset):
            price (float | Unset): Nightly price in the listing currency.
            min_nights (int | Unset): 1-1125, or -1 to use the listing default.
            max_nights (int | Unset): 1-1125, or -1 to use the listing default.
            closed_to_arrival (bool | Unset):
            closed_to_departure (bool | Unset):
            busy_subtype (UpdateAvailabilityAirbnbOnlyAvailabilityWriteOperationsItemBusySubtype | Unset): Why a blocked
                night is blocked. Defaults to `BLOCKED_BY_HOST`.
            notes (str | Unset):
            available_units (int | Unset): Airbnb multi-unit listings only: units left to sell.
     """

    dates: list[str] | Unset = UNSET
    start_date: datetime.date | Unset = UNSET
    end_date: datetime.date | Unset = UNSET
    available: bool | Unset = UNSET
    price: float | Unset = UNSET
    min_nights: int | Unset = UNSET
    max_nights: int | Unset = UNSET
    closed_to_arrival: bool | Unset = UNSET
    closed_to_departure: bool | Unset = UNSET
    busy_subtype: UpdateAvailabilityAirbnbOnlyAvailabilityWriteOperationsItemBusySubtype | Unset = UNSET
    notes: str | Unset = UNSET
    available_units: int | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        dates: list[str] | Unset = UNSET
        if not isinstance(self.dates, Unset):
            dates = self.dates



        start_date: str | Unset = UNSET
        if not isinstance(self.start_date, Unset):
            start_date = self.start_date.isoformat()

        end_date: str | Unset = UNSET
        if not isinstance(self.end_date, Unset):
            end_date = self.end_date.isoformat()

        available = self.available

        price = self.price

        min_nights = self.min_nights

        max_nights = self.max_nights

        closed_to_arrival = self.closed_to_arrival

        closed_to_departure = self.closed_to_departure

        busy_subtype: str | Unset = UNSET
        if not isinstance(self.busy_subtype, Unset):
            busy_subtype = self.busy_subtype.value


        notes = self.notes

        available_units = self.available_units


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if dates is not UNSET:
            field_dict["dates"] = dates
        if start_date is not UNSET:
            field_dict["startDate"] = start_date
        if end_date is not UNSET:
            field_dict["endDate"] = end_date
        if available is not UNSET:
            field_dict["available"] = available
        if price is not UNSET:
            field_dict["price"] = price
        if min_nights is not UNSET:
            field_dict["minNights"] = min_nights
        if max_nights is not UNSET:
            field_dict["maxNights"] = max_nights
        if closed_to_arrival is not UNSET:
            field_dict["closedToArrival"] = closed_to_arrival
        if closed_to_departure is not UNSET:
            field_dict["closedToDeparture"] = closed_to_departure
        if busy_subtype is not UNSET:
            field_dict["busySubtype"] = busy_subtype
        if notes is not UNSET:
            field_dict["notes"] = notes
        if available_units is not UNSET:
            field_dict["availableUnits"] = available_units

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        dates = cast(list[str], d.pop("dates", UNSET))


        _start_date = d.pop("startDate", UNSET)
        start_date: datetime.date | Unset
        if isinstance(_start_date,  Unset):
            start_date = UNSET
        else:
            start_date = isoparse(_start_date).date()




        _end_date = d.pop("endDate", UNSET)
        end_date: datetime.date | Unset
        if isinstance(_end_date,  Unset):
            end_date = UNSET
        else:
            end_date = isoparse(_end_date).date()




        available = d.pop("available", UNSET)

        price = d.pop("price", UNSET)

        min_nights = d.pop("minNights", UNSET)

        max_nights = d.pop("maxNights", UNSET)

        closed_to_arrival = d.pop("closedToArrival", UNSET)

        closed_to_departure = d.pop("closedToDeparture", UNSET)

        _busy_subtype = d.pop("busySubtype", UNSET)
        busy_subtype: UpdateAvailabilityAirbnbOnlyAvailabilityWriteOperationsItemBusySubtype | Unset
        if isinstance(_busy_subtype,  Unset):
            busy_subtype = UNSET
        else:
            busy_subtype = UpdateAvailabilityAirbnbOnlyAvailabilityWriteOperationsItemBusySubtype(_busy_subtype)




        notes = d.pop("notes", UNSET)

        available_units = d.pop("availableUnits", UNSET)

        update_availability_airbnb_only_availability_write_operations_item = cls(
            dates=dates,
            start_date=start_date,
            end_date=end_date,
            available=available,
            price=price,
            min_nights=min_nights,
            max_nights=max_nights,
            closed_to_arrival=closed_to_arrival,
            closed_to_departure=closed_to_departure,
            busy_subtype=busy_subtype,
            notes=notes,
            available_units=available_units,
        )

        return update_availability_airbnb_only_availability_write_operations_item

