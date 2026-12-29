from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.availability_batch_write_request_busy_subtype import AvailabilityBatchWriteRequestBusySubtype
from ..models.availability_batch_write_request_channels_item import AvailabilityBatchWriteRequestChannelsItem
from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.channel_scoped_availability_change import ChannelScopedAvailabilityChange





T = TypeVar("T", bound="AvailabilityBatchWriteRequest")



@_attrs_define
class AvailabilityBatchWriteRequest:
    """ 
        Attributes:
            dates (list[datetime.date]): ISO dates. Capped at 731 — Airbnb refuses calendar writes spanning more.
            property_ids (list[int]):
            available (bool | Unset): Block or unblock the dates.
            price (float | Unset): Nightly base price.
            min_nights (int | Unset):
            max_nights (int | Unset): Maximum stay for an arrival on these dates. Sent to Airbnb and Booking.com. Vrbo has
                no per-date maximum stay, so it is not sent there.
            closed_to_arrival (bool | Unset): No check-in on these dates (`true`), or check-in allowed again (`false`). Sent
                to Airbnb, Booking.com and Vrbo. Leaving it out keeps the current value.
            closed_to_departure (bool | Unset): No check-out on these dates (`true`), or check-out allowed again (`false`).
                Sent to Airbnb, Booking.com and Vrbo. Leaving it out keeps the current value.
            available_units (int | Unset): Rooms to sell on these dates, for a listing that sells several identical rooms
                (`unitCount` > 1, e.g. a Booking.com room type or an Airbnb multi-unit listing). Up to the listing's
                `unitCount`. Refused with `409 managed_by_pms` on a hotel PMS room type (Cloudbeds, Mews) — its PMS owns the
                room count — and with `409 invalid_state` above 1 on a listing whose units only Airbnb counts until multi-unit
                is turned on (`PATCH /v1/listings/{id}` `unitCount`). `capabilities.inventory.unitsToSell` on `GET
                /v1/listings/{id}` says whether it is writable.
            channels (list[AvailabilityBatchWriteRequestChannelsItem] | Unset): Send the change to these channels only; the
                calendars are written either way. A `price` with `channels` is the price those channels show.
            operations (list[ChannelScopedAvailabilityChange] | Unset): Several changes in one write, each with its own
                nights, applied to every property. Instead of `dates` + values.
            start_date (datetime.date | Unset): With `endDate`, instead of `dates` (inclusive).
            end_date (datetime.date | Unset):
            busy_subtype (AvailabilityBatchWriteRequestBusySubtype | Unset): Airbnb: why blocked nights are blocked.
            notes (str | Unset): Airbnb: the nights' note.
     """

    dates: list[datetime.date]
    property_ids: list[int]
    available: bool | Unset = UNSET
    price: float | Unset = UNSET
    min_nights: int | Unset = UNSET
    max_nights: int | Unset = UNSET
    closed_to_arrival: bool | Unset = UNSET
    closed_to_departure: bool | Unset = UNSET
    available_units: int | Unset = UNSET
    channels: list[AvailabilityBatchWriteRequestChannelsItem] | Unset = UNSET
    operations: list[ChannelScopedAvailabilityChange] | Unset = UNSET
    start_date: datetime.date | Unset = UNSET
    end_date: datetime.date | Unset = UNSET
    busy_subtype: AvailabilityBatchWriteRequestBusySubtype | Unset = UNSET
    notes: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.channel_scoped_availability_change import ChannelScopedAvailabilityChange
        dates = []
        for dates_item_data in self.dates:
            dates_item = dates_item_data.isoformat()
            dates.append(dates_item)



        property_ids = self.property_ids



        available = self.available

        price = self.price

        min_nights = self.min_nights

        max_nights = self.max_nights

        closed_to_arrival = self.closed_to_arrival

        closed_to_departure = self.closed_to_departure

        available_units = self.available_units

        channels: list[str] | Unset = UNSET
        if not isinstance(self.channels, Unset):
            channels = []
            for channels_item_data in self.channels:
                channels_item = channels_item_data.value
                channels.append(channels_item)



        operations: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.operations, Unset):
            operations = []
            for operations_item_data in self.operations:
                operations_item = operations_item_data.to_dict()
                operations.append(operations_item)



        start_date: str | Unset = UNSET
        if not isinstance(self.start_date, Unset):
            start_date = self.start_date.isoformat()

        end_date: str | Unset = UNSET
        if not isinstance(self.end_date, Unset):
            end_date = self.end_date.isoformat()

        busy_subtype: str | Unset = UNSET
        if not isinstance(self.busy_subtype, Unset):
            busy_subtype = self.busy_subtype.value


        notes = self.notes


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "dates": dates,
            "propertyIds": property_ids,
        })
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
        if available_units is not UNSET:
            field_dict["availableUnits"] = available_units
        if channels is not UNSET:
            field_dict["channels"] = channels
        if operations is not UNSET:
            field_dict["operations"] = operations
        if start_date is not UNSET:
            field_dict["startDate"] = start_date
        if end_date is not UNSET:
            field_dict["endDate"] = end_date
        if busy_subtype is not UNSET:
            field_dict["busySubtype"] = busy_subtype
        if notes is not UNSET:
            field_dict["notes"] = notes

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.channel_scoped_availability_change import ChannelScopedAvailabilityChange
        d = dict(src_dict)
        dates = []
        _dates = d.pop("dates")
        for dates_item_data in (_dates):
            dates_item = isoparse(dates_item_data).date()



            dates.append(dates_item)


        property_ids = cast(list[int], d.pop("propertyIds"))


        available = d.pop("available", UNSET)

        price = d.pop("price", UNSET)

        min_nights = d.pop("minNights", UNSET)

        max_nights = d.pop("maxNights", UNSET)

        closed_to_arrival = d.pop("closedToArrival", UNSET)

        closed_to_departure = d.pop("closedToDeparture", UNSET)

        available_units = d.pop("availableUnits", UNSET)

        _channels = d.pop("channels", UNSET)
        channels: list[AvailabilityBatchWriteRequestChannelsItem] | Unset = UNSET
        if _channels is not UNSET:
            channels = []
            for channels_item_data in _channels:
                channels_item = AvailabilityBatchWriteRequestChannelsItem(channels_item_data)



                channels.append(channels_item)


        _operations = d.pop("operations", UNSET)
        operations: list[ChannelScopedAvailabilityChange] | Unset = UNSET
        if _operations is not UNSET:
            operations = []
            for operations_item_data in _operations:
                operations_item = ChannelScopedAvailabilityChange.from_dict(operations_item_data)



                operations.append(operations_item)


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




        _busy_subtype = d.pop("busySubtype", UNSET)
        busy_subtype: AvailabilityBatchWriteRequestBusySubtype | Unset
        if isinstance(_busy_subtype,  Unset):
            busy_subtype = UNSET
        else:
            busy_subtype = AvailabilityBatchWriteRequestBusySubtype(_busy_subtype)




        notes = d.pop("notes", UNSET)

        availability_batch_write_request = cls(
            dates=dates,
            property_ids=property_ids,
            available=available,
            price=price,
            min_nights=min_nights,
            max_nights=max_nights,
            closed_to_arrival=closed_to_arrival,
            closed_to_departure=closed_to_departure,
            available_units=available_units,
            channels=channels,
            operations=operations,
            start_date=start_date,
            end_date=end_date,
            busy_subtype=busy_subtype,
            notes=notes,
        )


        availability_batch_write_request.additional_properties = d
        return availability_batch_write_request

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
