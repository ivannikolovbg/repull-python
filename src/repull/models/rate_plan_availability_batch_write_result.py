from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.rate_plan_availability_batch_write_result_applied import RatePlanAvailabilityBatchWriteResultApplied
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.rate_plan_availability_batch_write_result_hotels_item import RatePlanAvailabilityBatchWriteResultHotelsItem
  from ..models.rate_plan_availability_batch_write_result_items_item import RatePlanAvailabilityBatchWriteResultItemsItem





T = TypeVar("T", bound="RatePlanAvailabilityBatchWriteResult")



@_attrs_define
class RatePlanAvailabilityBatchWriteResult:
    """ 
        Attributes:
            applied (RatePlanAvailabilityBatchWriteResultApplied | Unset):
            items (list[RatePlanAvailabilityBatchWriteResultItemsItem] | Unset):
            hotels (list[RatePlanAvailabilityBatchWriteResultHotelsItem] | Unset):
     """

    applied: RatePlanAvailabilityBatchWriteResultApplied | Unset = UNSET
    items: list[RatePlanAvailabilityBatchWriteResultItemsItem] | Unset = UNSET
    hotels: list[RatePlanAvailabilityBatchWriteResultHotelsItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.rate_plan_availability_batch_write_result_hotels_item import RatePlanAvailabilityBatchWriteResultHotelsItem
        from ..models.rate_plan_availability_batch_write_result_items_item import RatePlanAvailabilityBatchWriteResultItemsItem
        applied: str | Unset = UNSET
        if not isinstance(self.applied, Unset):
            applied = self.applied.value


        items: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.items, Unset):
            items = []
            for items_item_data in self.items:
                items_item = items_item_data.to_dict()
                items.append(items_item)



        hotels: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.hotels, Unset):
            hotels = []
            for hotels_item_data in self.hotels:
                hotels_item = hotels_item_data.to_dict()
                hotels.append(hotels_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if applied is not UNSET:
            field_dict["applied"] = applied
        if items is not UNSET:
            field_dict["items"] = items
        if hotels is not UNSET:
            field_dict["hotels"] = hotels

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.rate_plan_availability_batch_write_result_hotels_item import RatePlanAvailabilityBatchWriteResultHotelsItem
        from ..models.rate_plan_availability_batch_write_result_items_item import RatePlanAvailabilityBatchWriteResultItemsItem
        d = dict(src_dict)
        _applied = d.pop("applied", UNSET)
        applied: RatePlanAvailabilityBatchWriteResultApplied | Unset
        if isinstance(_applied,  Unset):
            applied = UNSET
        else:
            applied = RatePlanAvailabilityBatchWriteResultApplied(_applied)




        _items = d.pop("items", UNSET)
        items: list[RatePlanAvailabilityBatchWriteResultItemsItem] | Unset = UNSET
        if _items is not UNSET:
            items = []
            for items_item_data in _items:
                items_item = RatePlanAvailabilityBatchWriteResultItemsItem.from_dict(items_item_data)



                items.append(items_item)


        _hotels = d.pop("hotels", UNSET)
        hotels: list[RatePlanAvailabilityBatchWriteResultHotelsItem] | Unset = UNSET
        if _hotels is not UNSET:
            hotels = []
            for hotels_item_data in _hotels:
                hotels_item = RatePlanAvailabilityBatchWriteResultHotelsItem.from_dict(hotels_item_data)



                hotels.append(hotels_item)


        rate_plan_availability_batch_write_result = cls(
            applied=applied,
            items=items,
            hotels=hotels,
        )


        rate_plan_availability_batch_write_result.additional_properties = d
        return rate_plan_availability_batch_write_result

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
