from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.availability_operations_write_channels_item import AvailabilityOperationsWriteChannelsItem
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.channel_scoped_availability_change import ChannelScopedAvailabilityChange





T = TypeVar("T", bound="AvailabilityOperationsWrite")



@_attrs_define
class AvailabilityOperationsWrite:
    """ Different values per night in ONE write, pushed to every connected channel (Airbnb, Booking.com, Vrbo, Expedia, …) —
    or only to `channels` when sent. Each operation names its nights (`dates`, or `startDate` + `endDate`, inclusive)
    and the values to set on them; a night named by two operations takes the later one's values, field by field. At most
    731 operations and 731 distinct nights per call. Every field other than `channels` goes inside the operations.

        Example:
            {'operations': [{'dates': ['2027-01-01'], 'price': 189, 'minNights': 2}, {'dates': ['2027-01-02'], 'price':
                174}, {'startDate': '2027-01-03', 'endDate': '2027-01-09', 'price': 152, 'minNights': 1}, {'dates':
                ['2027-01-10:2027-01-12'], 'available': False}]}

        Attributes:
            operations (list[ChannelScopedAvailabilityChange]): The changes, each with its own nights and values.
            channels (list[AvailabilityOperationsWriteChannelsItem] | Unset): Optional. Send the change to these channels
                only (the calendar is written either way). A `price` with `channels` is the price those channels show.
     """

    operations: list[ChannelScopedAvailabilityChange]
    channels: list[AvailabilityOperationsWriteChannelsItem] | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.channel_scoped_availability_change import ChannelScopedAvailabilityChange
        operations = []
        for operations_item_data in self.operations:
            operations_item = operations_item_data.to_dict()
            operations.append(operations_item)



        channels: list[str] | Unset = UNSET
        if not isinstance(self.channels, Unset):
            channels = []
            for channels_item_data in self.channels:
                channels_item = channels_item_data.value
                channels.append(channels_item)




        field_dict: dict[str, Any] = {}

        field_dict.update({
            "operations": operations,
        })
        if channels is not UNSET:
            field_dict["channels"] = channels

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.channel_scoped_availability_change import ChannelScopedAvailabilityChange
        d = dict(src_dict)
        operations = []
        _operations = d.pop("operations")
        for operations_item_data in (_operations):
            operations_item = ChannelScopedAvailabilityChange.from_dict(operations_item_data)



            operations.append(operations_item)


        _channels = d.pop("channels", UNSET)
        channels: list[AvailabilityOperationsWriteChannelsItem] | Unset = UNSET
        if _channels is not UNSET:
            channels = []
            for channels_item_data in _channels:
                channels_item = AvailabilityOperationsWriteChannelsItem(channels_item_data)



                channels.append(channels_item)


        availability_operations_write = cls(
            operations=operations,
            channels=channels,
        )

        return availability_operations_write

