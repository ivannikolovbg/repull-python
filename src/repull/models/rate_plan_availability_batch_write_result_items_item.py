from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="RatePlanAvailabilityBatchWriteResultItemsItem")



@_attrs_define
class RatePlanAvailabilityBatchWriteResultItemsItem:
    """ 
        Attributes:
            index (int | Unset):
            property_id (str | Unset):
            hotel_id (str | Unset):
            room_id (str | Unset):
            rate_plan_id (str | Unset):
            applied (str | Unset): The outcome of the writes to this item's Booking.com property.
            rate_updates (list[int] | Unset): Positions of this item's nights in that property's `rates` report
                (`occupancy[]`, verification rows).
            availability_updates (list[int] | Unset): Positions of this item's nights in that property's `availability`
                report.
     """

    index: int | Unset = UNSET
    property_id: str | Unset = UNSET
    hotel_id: str | Unset = UNSET
    room_id: str | Unset = UNSET
    rate_plan_id: str | Unset = UNSET
    applied: str | Unset = UNSET
    rate_updates: list[int] | Unset = UNSET
    availability_updates: list[int] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        index = self.index

        property_id = self.property_id

        hotel_id = self.hotel_id

        room_id = self.room_id

        rate_plan_id = self.rate_plan_id

        applied = self.applied

        rate_updates: list[int] | Unset = UNSET
        if not isinstance(self.rate_updates, Unset):
            rate_updates = self.rate_updates



        availability_updates: list[int] | Unset = UNSET
        if not isinstance(self.availability_updates, Unset):
            availability_updates = self.availability_updates




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if index is not UNSET:
            field_dict["index"] = index
        if property_id is not UNSET:
            field_dict["propertyId"] = property_id
        if hotel_id is not UNSET:
            field_dict["hotelId"] = hotel_id
        if room_id is not UNSET:
            field_dict["roomId"] = room_id
        if rate_plan_id is not UNSET:
            field_dict["ratePlanId"] = rate_plan_id
        if applied is not UNSET:
            field_dict["applied"] = applied
        if rate_updates is not UNSET:
            field_dict["rateUpdates"] = rate_updates
        if availability_updates is not UNSET:
            field_dict["availabilityUpdates"] = availability_updates

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        index = d.pop("index", UNSET)

        property_id = d.pop("propertyId", UNSET)

        hotel_id = d.pop("hotelId", UNSET)

        room_id = d.pop("roomId", UNSET)

        rate_plan_id = d.pop("ratePlanId", UNSET)

        applied = d.pop("applied", UNSET)

        rate_updates = cast(list[int], d.pop("rateUpdates", UNSET))


        availability_updates = cast(list[int], d.pop("availabilityUpdates", UNSET))


        rate_plan_availability_batch_write_result_items_item = cls(
            index=index,
            property_id=property_id,
            hotel_id=hotel_id,
            room_id=room_id,
            rate_plan_id=rate_plan_id,
            applied=applied,
            rate_updates=rate_updates,
            availability_updates=availability_updates,
        )


        rate_plan_availability_batch_write_result_items_item.additional_properties = d
        return rate_plan_availability_batch_write_result_items_item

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
