from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.rate_plan_availability_batch_write_request_items_item import RatePlanAvailabilityBatchWriteRequestItemsItem





T = TypeVar("T", bound="RatePlanAvailabilityBatchWriteRequest")



@_attrs_define
class RatePlanAvailabilityBatchWriteRequest:
    """ 
        Attributes:
            items (list[RatePlanAvailabilityBatchWriteRequestItemsItem]): Booking.com rate plans only: `ratePlanId` is
                `booking:<id>` (or the bare Booking.com id) and `channels`, if sent, is `["booking"]`. An Expedia rate plan
                (`expedia:<id>`) is written one listing at a time with `PUT /v1/availability/{propertyId}`.
            verify (bool | Unset): Read every write back off Booking.com. Default: True.
     """

    items: list[RatePlanAvailabilityBatchWriteRequestItemsItem]
    verify: bool | Unset = True
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.rate_plan_availability_batch_write_request_items_item import RatePlanAvailabilityBatchWriteRequestItemsItem
        items = []
        for items_item_data in self.items:
            items_item = items_item_data.to_dict()
            items.append(items_item)



        verify = self.verify


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "items": items,
        })
        if verify is not UNSET:
            field_dict["verify"] = verify

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.rate_plan_availability_batch_write_request_items_item import RatePlanAvailabilityBatchWriteRequestItemsItem
        d = dict(src_dict)
        items = []
        _items = d.pop("items")
        for items_item_data in (_items):
            items_item = RatePlanAvailabilityBatchWriteRequestItemsItem.from_dict(items_item_data)



            items.append(items_item)


        verify = d.pop("verify", UNSET)

        rate_plan_availability_batch_write_request = cls(
            items=items,
            verify=verify,
        )


        rate_plan_availability_batch_write_request.additional_properties = d
        return rate_plan_availability_batch_write_request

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
