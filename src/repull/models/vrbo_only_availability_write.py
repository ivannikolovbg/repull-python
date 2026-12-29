from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.vrbo_only_availability_write_channels_item import VrboOnlyAvailabilityWriteChannelsItem
from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.vrbo_only_availability_write_operations_item import VrboOnlyAvailabilityWriteOperationsItem





T = TypeVar("T", bound="VrboOnlyAvailabilityWrite")



@_attrs_define
class VrboOnlyAvailabilityWrite:
    """ The push goes to Vrbo only (a `ChannelScopedAvailabilityWrite` naming Vrbo, answered with the Vrbo calendar job).
    Either `operations[]`, or one change at the top level.

        Example:
            {'channels': ['vrbo'], 'operations': [{'startDate': '2027-01-10', 'endDate': '2027-01-12', 'price': 240,
                'minNights': 2}, {'dates': ['2027-02-14'], 'available': False}]}

        Attributes:
            channels (list[VrboOnlyAvailabilityWriteChannelsItem]):  Example: ['vrbo'].
            operations (list[VrboOnlyAvailabilityWriteOperationsItem] | Unset):
            dates (list[str] | Unset):
            start_date (datetime.date | Unset):
            end_date (datetime.date | Unset):
            available (bool | Unset):
            price (float | Unset):
            min_nights (int | Unset):
            closed_to_arrival (bool | Unset):
            closed_to_departure (bool | Unset):
     """

    channels: list[VrboOnlyAvailabilityWriteChannelsItem]
    operations: list[VrboOnlyAvailabilityWriteOperationsItem] | Unset = UNSET
    dates: list[str] | Unset = UNSET
    start_date: datetime.date | Unset = UNSET
    end_date: datetime.date | Unset = UNSET
    available: bool | Unset = UNSET
    price: float | Unset = UNSET
    min_nights: int | Unset = UNSET
    closed_to_arrival: bool | Unset = UNSET
    closed_to_departure: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.vrbo_only_availability_write_operations_item import VrboOnlyAvailabilityWriteOperationsItem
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

        closed_to_arrival = self.closed_to_arrival

        closed_to_departure = self.closed_to_departure


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "channels": channels,
        })
        if operations is not UNSET:
            field_dict["operations"] = operations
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
        if closed_to_arrival is not UNSET:
            field_dict["closedToArrival"] = closed_to_arrival
        if closed_to_departure is not UNSET:
            field_dict["closedToDeparture"] = closed_to_departure

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.vrbo_only_availability_write_operations_item import VrboOnlyAvailabilityWriteOperationsItem
        d = dict(src_dict)
        channels = []
        _channels = d.pop("channels")
        for channels_item_data in (_channels):
            channels_item = VrboOnlyAvailabilityWriteChannelsItem(channels_item_data)



            channels.append(channels_item)


        _operations = d.pop("operations", UNSET)
        operations: list[VrboOnlyAvailabilityWriteOperationsItem] | Unset = UNSET
        if _operations is not UNSET:
            operations = []
            for operations_item_data in _operations:
                operations_item = VrboOnlyAvailabilityWriteOperationsItem.from_dict(operations_item_data)



                operations.append(operations_item)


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

        closed_to_arrival = d.pop("closedToArrival", UNSET)

        closed_to_departure = d.pop("closedToDeparture", UNSET)

        vrbo_only_availability_write = cls(
            channels=channels,
            operations=operations,
            dates=dates,
            start_date=start_date,
            end_date=end_date,
            available=available,
            price=price,
            min_nights=min_nights,
            closed_to_arrival=closed_to_arrival,
            closed_to_departure=closed_to_departure,
        )


        vrbo_only_availability_write.additional_properties = d
        return vrbo_only_availability_write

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
