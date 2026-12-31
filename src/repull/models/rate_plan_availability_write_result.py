from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.rate_plan_availability_write_result_applied import RatePlanAvailabilityWriteResultApplied
from ..models.rate_plan_availability_write_result_channel import RatePlanAvailabilityWriteResultChannel
from ..models.rate_plan_availability_write_result_pricing_model import RatePlanAvailabilityWriteResultPricingModel
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.rate_plan_availability_write_result_availability import RatePlanAvailabilityWriteResultAvailability
  from ..models.rate_plan_availability_write_result_mismatches_item import RatePlanAvailabilityWriteResultMismatchesItem
  from ..models.rate_plan_availability_write_result_ranges_item import RatePlanAvailabilityWriteResultRangesItem
  from ..models.rate_plan_availability_write_result_rates import RatePlanAvailabilityWriteResultRates





T = TypeVar("T", bound="RatePlanAvailabilityWriteResult")



@_attrs_define
class RatePlanAvailabilityWriteResult:
    """ 
        Attributes:
            property_id (str | Unset):
            channel (RatePlanAvailabilityWriteResultChannel | Unset):
            hotel_id (str | Unset):
            room_id (str | Unset):
            rate_plan_id (str | Unset):
            pricing_model (RatePlanAvailabilityWriteResultPricingModel | Unset): Expedia: how the property prices.
            dates (int | Unset):
            ranges (list[RatePlanAvailabilityWriteResultRangesItem] | Unset): Expedia: each date range sent and whether
                Partner Central took it.
            mismatches (list[RatePlanAvailabilityWriteResultMismatchesItem] | Unset): Expedia: nights Partner Central reads
                back differently (`field` is `price`, `occupancyPrices.<guests>`, `minNights`, …; `got: null` = not in the read-
                back).
            warning (str | Unset): Expedia: set while the property's rates & availability sync is on — the listing calendar
                is unchanged, so the next push of these nights sends its values.
            applied (RatePlanAvailabilityWriteResultApplied | Unset): `verified`: read back, Booking.com holds what was
                sent. `acknowledged`: Booking.com took it and nothing was read back (`verify: false`, or rooms to sell).
                `unverified`: not read back. `mismatch`: read back and some nights differ. `partial`: one part landed and
                another did not. `rejected`: Booking.com refused it.
            rates (RatePlanAvailabilityWriteResultRates | Unset): The price write's report (when a price was sent): the same
                body `PUT /v1/channels/booking/availability` with `type: "rates"` returns.
            availability (RatePlanAvailabilityWriteResultAvailability | Unset): The rooms-to-sell and restriction write's
                report: the same body `PUT /v1/channels/booking/availability` with `type: "availability"` returns.
     """

    property_id: str | Unset = UNSET
    channel: RatePlanAvailabilityWriteResultChannel | Unset = UNSET
    hotel_id: str | Unset = UNSET
    room_id: str | Unset = UNSET
    rate_plan_id: str | Unset = UNSET
    pricing_model: RatePlanAvailabilityWriteResultPricingModel | Unset = UNSET
    dates: int | Unset = UNSET
    ranges: list[RatePlanAvailabilityWriteResultRangesItem] | Unset = UNSET
    mismatches: list[RatePlanAvailabilityWriteResultMismatchesItem] | Unset = UNSET
    warning: str | Unset = UNSET
    applied: RatePlanAvailabilityWriteResultApplied | Unset = UNSET
    rates: RatePlanAvailabilityWriteResultRates | Unset = UNSET
    availability: RatePlanAvailabilityWriteResultAvailability | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.rate_plan_availability_write_result_availability import RatePlanAvailabilityWriteResultAvailability
        from ..models.rate_plan_availability_write_result_mismatches_item import RatePlanAvailabilityWriteResultMismatchesItem
        from ..models.rate_plan_availability_write_result_ranges_item import RatePlanAvailabilityWriteResultRangesItem
        from ..models.rate_plan_availability_write_result_rates import RatePlanAvailabilityWriteResultRates
        property_id = self.property_id

        channel: str | Unset = UNSET
        if not isinstance(self.channel, Unset):
            channel = self.channel.value


        hotel_id = self.hotel_id

        room_id = self.room_id

        rate_plan_id = self.rate_plan_id

        pricing_model: str | Unset = UNSET
        if not isinstance(self.pricing_model, Unset):
            pricing_model = self.pricing_model.value


        dates = self.dates

        ranges: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.ranges, Unset):
            ranges = []
            for ranges_item_data in self.ranges:
                ranges_item = ranges_item_data.to_dict()
                ranges.append(ranges_item)



        mismatches: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.mismatches, Unset):
            mismatches = []
            for mismatches_item_data in self.mismatches:
                mismatches_item = mismatches_item_data.to_dict()
                mismatches.append(mismatches_item)



        warning = self.warning

        applied: str | Unset = UNSET
        if not isinstance(self.applied, Unset):
            applied = self.applied.value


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
        if property_id is not UNSET:
            field_dict["propertyId"] = property_id
        if channel is not UNSET:
            field_dict["channel"] = channel
        if hotel_id is not UNSET:
            field_dict["hotelId"] = hotel_id
        if room_id is not UNSET:
            field_dict["roomId"] = room_id
        if rate_plan_id is not UNSET:
            field_dict["ratePlanId"] = rate_plan_id
        if pricing_model is not UNSET:
            field_dict["pricingModel"] = pricing_model
        if dates is not UNSET:
            field_dict["dates"] = dates
        if ranges is not UNSET:
            field_dict["ranges"] = ranges
        if mismatches is not UNSET:
            field_dict["mismatches"] = mismatches
        if warning is not UNSET:
            field_dict["warning"] = warning
        if applied is not UNSET:
            field_dict["applied"] = applied
        if rates is not UNSET:
            field_dict["rates"] = rates
        if availability is not UNSET:
            field_dict["availability"] = availability

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.rate_plan_availability_write_result_availability import RatePlanAvailabilityWriteResultAvailability
        from ..models.rate_plan_availability_write_result_mismatches_item import RatePlanAvailabilityWriteResultMismatchesItem
        from ..models.rate_plan_availability_write_result_ranges_item import RatePlanAvailabilityWriteResultRangesItem
        from ..models.rate_plan_availability_write_result_rates import RatePlanAvailabilityWriteResultRates
        d = dict(src_dict)
        property_id = d.pop("propertyId", UNSET)

        _channel = d.pop("channel", UNSET)
        channel: RatePlanAvailabilityWriteResultChannel | Unset
        if isinstance(_channel,  Unset):
            channel = UNSET
        else:
            channel = RatePlanAvailabilityWriteResultChannel(_channel)




        hotel_id = d.pop("hotelId", UNSET)

        room_id = d.pop("roomId", UNSET)

        rate_plan_id = d.pop("ratePlanId", UNSET)

        _pricing_model = d.pop("pricingModel", UNSET)
        pricing_model: RatePlanAvailabilityWriteResultPricingModel | Unset
        if isinstance(_pricing_model,  Unset):
            pricing_model = UNSET
        else:
            pricing_model = RatePlanAvailabilityWriteResultPricingModel(_pricing_model)




        dates = d.pop("dates", UNSET)

        _ranges = d.pop("ranges", UNSET)
        ranges: list[RatePlanAvailabilityWriteResultRangesItem] | Unset = UNSET
        if _ranges is not UNSET:
            ranges = []
            for ranges_item_data in _ranges:
                ranges_item = RatePlanAvailabilityWriteResultRangesItem.from_dict(ranges_item_data)



                ranges.append(ranges_item)


        _mismatches = d.pop("mismatches", UNSET)
        mismatches: list[RatePlanAvailabilityWriteResultMismatchesItem] | Unset = UNSET
        if _mismatches is not UNSET:
            mismatches = []
            for mismatches_item_data in _mismatches:
                mismatches_item = RatePlanAvailabilityWriteResultMismatchesItem.from_dict(mismatches_item_data)



                mismatches.append(mismatches_item)


        warning = d.pop("warning", UNSET)

        _applied = d.pop("applied", UNSET)
        applied: RatePlanAvailabilityWriteResultApplied | Unset
        if isinstance(_applied,  Unset):
            applied = UNSET
        else:
            applied = RatePlanAvailabilityWriteResultApplied(_applied)




        _rates = d.pop("rates", UNSET)
        rates: RatePlanAvailabilityWriteResultRates | Unset
        if isinstance(_rates,  Unset):
            rates = UNSET
        else:
            rates = RatePlanAvailabilityWriteResultRates.from_dict(_rates)




        _availability = d.pop("availability", UNSET)
        availability: RatePlanAvailabilityWriteResultAvailability | Unset
        if isinstance(_availability,  Unset):
            availability = UNSET
        else:
            availability = RatePlanAvailabilityWriteResultAvailability.from_dict(_availability)




        rate_plan_availability_write_result = cls(
            property_id=property_id,
            channel=channel,
            hotel_id=hotel_id,
            room_id=room_id,
            rate_plan_id=rate_plan_id,
            pricing_model=pricing_model,
            dates=dates,
            ranges=ranges,
            mismatches=mismatches,
            warning=warning,
            applied=applied,
            rates=rates,
            availability=availability,
        )


        rate_plan_availability_write_result.additional_properties = d
        return rate_plan_availability_write_result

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
