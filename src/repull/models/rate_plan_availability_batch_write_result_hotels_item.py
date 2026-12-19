from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.rate_plan_availability_batch_write_result_hotels_item_availability import RatePlanAvailabilityBatchWriteResultHotelsItemAvailability
  from ..models.rate_plan_availability_batch_write_result_hotels_item_rates import RatePlanAvailabilityBatchWriteResultHotelsItemRates





T = TypeVar("T", bound="RatePlanAvailabilityBatchWriteResultHotelsItem")



@_attrs_define
class RatePlanAvailabilityBatchWriteResultHotelsItem:
    """ 
        Attributes:
            hotel_id (str | Unset):
            items (list[int] | Unset):
            applied (str | Unset):
            rates (RatePlanAvailabilityBatchWriteResultHotelsItemRates | Unset): The body `PUT
                /v1/channels/booking/availability` with `type: "rates"` returns for the same updates.
            availability (RatePlanAvailabilityBatchWriteResultHotelsItemAvailability | Unset): The body `PUT
                /v1/channels/booking/availability` with `type: "availability"` returns for the same updates.
     """

    hotel_id: str | Unset = UNSET
    items: list[int] | Unset = UNSET
    applied: str | Unset = UNSET
    rates: RatePlanAvailabilityBatchWriteResultHotelsItemRates | Unset = UNSET
    availability: RatePlanAvailabilityBatchWriteResultHotelsItemAvailability | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.rate_plan_availability_batch_write_result_hotels_item_availability import RatePlanAvailabilityBatchWriteResultHotelsItemAvailability
        from ..models.rate_plan_availability_batch_write_result_hotels_item_rates import RatePlanAvailabilityBatchWriteResultHotelsItemRates
        hotel_id = self.hotel_id

        items: list[int] | Unset = UNSET
        if not isinstance(self.items, Unset):
            items = self.items



        applied = self.applied

        rates: dict[str, Any] | Unset = UNSET
        if not isinstance(self.rates, Unset):
            rates = self.rates.to_dict()

        availability: dict[str, Any] | Unset = UNSET
        if not isinstance(self.availability, Unset):
            availability = self.availability.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if hotel_id is not UNSET:
            field_dict["hotelId"] = hotel_id
        if items is not UNSET:
            field_dict["items"] = items
        if applied is not UNSET:
            field_dict["applied"] = applied
        if rates is not UNSET:
            field_dict["rates"] = rates
        if availability is not UNSET:
            field_dict["availability"] = availability

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.rate_plan_availability_batch_write_result_hotels_item_availability import RatePlanAvailabilityBatchWriteResultHotelsItemAvailability
        from ..models.rate_plan_availability_batch_write_result_hotels_item_rates import RatePlanAvailabilityBatchWriteResultHotelsItemRates
        d = dict(src_dict)
        hotel_id = d.pop("hotelId", UNSET)

        items = cast(list[int], d.pop("items", UNSET))


        applied = d.pop("applied", UNSET)

        _rates = d.pop("rates", UNSET)
        rates: RatePlanAvailabilityBatchWriteResultHotelsItemRates | Unset
        if isinstance(_rates,  Unset):
            rates = UNSET
        else:
            rates = RatePlanAvailabilityBatchWriteResultHotelsItemRates.from_dict(_rates)




        _availability = d.pop("availability", UNSET)
        availability: RatePlanAvailabilityBatchWriteResultHotelsItemAvailability | Unset
        if isinstance(_availability,  Unset):
            availability = UNSET
        else:
            availability = RatePlanAvailabilityBatchWriteResultHotelsItemAvailability.from_dict(_availability)




        rate_plan_availability_batch_write_result_hotels_item = cls(
            hotel_id=hotel_id,
            items=items,
            applied=applied,
            rates=rates,
            availability=availability,
        )


        rate_plan_availability_batch_write_result_hotels_item.additional_properties = d
        return rate_plan_availability_batch_write_result_hotels_item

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
