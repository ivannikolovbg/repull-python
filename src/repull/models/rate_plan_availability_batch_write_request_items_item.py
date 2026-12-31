from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.rate_plan_availability_write_request_channels_item import RatePlanAvailabilityWriteRequestChannelsItem
from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.occupancy_price import OccupancyPrice





T = TypeVar("T", bound="RatePlanAvailabilityBatchWriteRequestItemsItem")



@_attrs_define
class RatePlanAvailabilityBatchWriteRequestItemsItem:
    """ 
        Attributes:
            dates (list[datetime.date]):
            rate_plan_id (str): `booking:<id>` (or the bare Booking.com id) or `expedia:<id>`: a `ratePlanId` from `rates[]`
                on `GET /v1/availability/{propertyId}?source=channel`, or an `id` from `GET /v1/listings/{id}/rate-plans`.
                Example: booking:30000004.
            property_id (int): The listing (Booking.com room) to write.
            channels (list[RatePlanAvailabilityWriteRequestChannelsItem] | Unset): Optional. A rate-plan write reaches the
                plan's channel only.
            price (float | Unset): Nightly price. The guest count is the rate plan's own (read from Booking.com). Expedia:
                only on a property with `pricingModel: per_day`.
            occupancy_prices (list[OccupancyPrice] | Unset): Instead of `price`. Booking.com: the price for the rate plan's
                full occupancy (the entry with the most guests) and, optionally, a single-guest price (`guests: 1`); prices for
                other guest counts come from occupancy rules (`PATCH /v1/listings/{id}/rate-plans/{ratePlanId}` with
                `occupancyRules`). Expedia: a rate for each guest count you send (1 up to the room type's maximum), on a
                property with `pricingModel: occupancy_based` only — on a `per_day` property it is `422
                pricing_model_not_supported`, naming the model and how to switch.
            currency (str | Unset): ISO currency of the prices. Defaults to the listing's currency. Example: EUR.
            min_nights (int | Unset): Minimum stay through these nights. `0` clears it.
            max_nights (int | Unset):
            min_nights_arrival (int | Unset): Minimum stay for a stay arriving on these nights.
            max_nights_arrival (int | Unset):
            min_advance_res (str | Unset): Advance booking window, minimum: how far ahead of arrival a booking must be made,
                as Booking.com takes it — days and/or hours as `nD`, `nH` or `nDnH` (`2D`, `12H`, `1D6H`), at most `360D`; `0D`
                removes it. Each night keeps its own open/closed status. Example: 2D.
            max_advance_res (str | Unset): Advance booking window, maximum: how far ahead of arrival a booking may be made.
                Same format as `minAdvanceRes`. Example: 300D.
            closed_to_arrival (bool | Unset):
            closed_to_departure (bool | Unset):
            available (bool | Unset): `false` stops sale of the room on Booking.com on these dates (same as `closed: true`).
            closed (bool | Unset): Booking.com stop-sell for the room on these dates.
            available_units (int | Unset): Rooms to sell.
            verify (bool | Unset): Read prices and restrictions back off Booking.com after the write, so `applied` says what
                Booking.com holds. Default: True.
            hotel_id (str | Unset): The Booking.com property, when the listing is published under several.
     """

    dates: list[datetime.date]
    rate_plan_id: str
    property_id: int
    channels: list[RatePlanAvailabilityWriteRequestChannelsItem] | Unset = UNSET
    price: float | Unset = UNSET
    occupancy_prices: list[OccupancyPrice] | Unset = UNSET
    currency: str | Unset = UNSET
    min_nights: int | Unset = UNSET
    max_nights: int | Unset = UNSET
    min_nights_arrival: int | Unset = UNSET
    max_nights_arrival: int | Unset = UNSET
    min_advance_res: str | Unset = UNSET
    max_advance_res: str | Unset = UNSET
    closed_to_arrival: bool | Unset = UNSET
    closed_to_departure: bool | Unset = UNSET
    available: bool | Unset = UNSET
    closed: bool | Unset = UNSET
    available_units: int | Unset = UNSET
    verify: bool | Unset = True
    hotel_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.occupancy_price import OccupancyPrice
        dates = []
        for dates_item_data in self.dates:
            dates_item = dates_item_data.isoformat()
            dates.append(dates_item)



        rate_plan_id = self.rate_plan_id

        property_id = self.property_id

        channels: list[str] | Unset = UNSET
        if not isinstance(self.channels, Unset):
            channels = []
            for channels_item_data in self.channels:
                channels_item = channels_item_data.value
                channels.append(channels_item)



        price = self.price

        occupancy_prices: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.occupancy_prices, Unset):
            occupancy_prices = []
            for occupancy_prices_item_data in self.occupancy_prices:
                occupancy_prices_item = occupancy_prices_item_data.to_dict()
                occupancy_prices.append(occupancy_prices_item)



        currency = self.currency

        min_nights = self.min_nights

        max_nights = self.max_nights

        min_nights_arrival = self.min_nights_arrival

        max_nights_arrival = self.max_nights_arrival

        min_advance_res = self.min_advance_res

        max_advance_res = self.max_advance_res

        closed_to_arrival = self.closed_to_arrival

        closed_to_departure = self.closed_to_departure

        available = self.available

        closed = self.closed

        available_units = self.available_units

        verify = self.verify

        hotel_id = self.hotel_id


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "dates": dates,
            "ratePlanId": rate_plan_id,
            "propertyId": property_id,
        })
        if channels is not UNSET:
            field_dict["channels"] = channels
        if price is not UNSET:
            field_dict["price"] = price
        if occupancy_prices is not UNSET:
            field_dict["occupancyPrices"] = occupancy_prices
        if currency is not UNSET:
            field_dict["currency"] = currency
        if min_nights is not UNSET:
            field_dict["minNights"] = min_nights
        if max_nights is not UNSET:
            field_dict["maxNights"] = max_nights
        if min_nights_arrival is not UNSET:
            field_dict["minNightsArrival"] = min_nights_arrival
        if max_nights_arrival is not UNSET:
            field_dict["maxNightsArrival"] = max_nights_arrival
        if min_advance_res is not UNSET:
            field_dict["minAdvanceRes"] = min_advance_res
        if max_advance_res is not UNSET:
            field_dict["maxAdvanceRes"] = max_advance_res
        if closed_to_arrival is not UNSET:
            field_dict["closedToArrival"] = closed_to_arrival
        if closed_to_departure is not UNSET:
            field_dict["closedToDeparture"] = closed_to_departure
        if available is not UNSET:
            field_dict["available"] = available
        if closed is not UNSET:
            field_dict["closed"] = closed
        if available_units is not UNSET:
            field_dict["availableUnits"] = available_units
        if verify is not UNSET:
            field_dict["verify"] = verify
        if hotel_id is not UNSET:
            field_dict["hotelId"] = hotel_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.occupancy_price import OccupancyPrice
        d = dict(src_dict)
        dates = []
        _dates = d.pop("dates")
        for dates_item_data in (_dates):
            dates_item = isoparse(dates_item_data).date()



            dates.append(dates_item)


        rate_plan_id = d.pop("ratePlanId")

        property_id = d.pop("propertyId")

        _channels = d.pop("channels", UNSET)
        channels: list[RatePlanAvailabilityWriteRequestChannelsItem] | Unset = UNSET
        if _channels is not UNSET:
            channels = []
            for channels_item_data in _channels:
                channels_item = RatePlanAvailabilityWriteRequestChannelsItem(channels_item_data)



                channels.append(channels_item)


        price = d.pop("price", UNSET)

        _occupancy_prices = d.pop("occupancyPrices", UNSET)
        occupancy_prices: list[OccupancyPrice] | Unset = UNSET
        if _occupancy_prices is not UNSET:
            occupancy_prices = []
            for occupancy_prices_item_data in _occupancy_prices:
                occupancy_prices_item = OccupancyPrice.from_dict(occupancy_prices_item_data)



                occupancy_prices.append(occupancy_prices_item)


        currency = d.pop("currency", UNSET)

        min_nights = d.pop("minNights", UNSET)

        max_nights = d.pop("maxNights", UNSET)

        min_nights_arrival = d.pop("minNightsArrival", UNSET)

        max_nights_arrival = d.pop("maxNightsArrival", UNSET)

        min_advance_res = d.pop("minAdvanceRes", UNSET)

        max_advance_res = d.pop("maxAdvanceRes", UNSET)

        closed_to_arrival = d.pop("closedToArrival", UNSET)

        closed_to_departure = d.pop("closedToDeparture", UNSET)

        available = d.pop("available", UNSET)

        closed = d.pop("closed", UNSET)

        available_units = d.pop("availableUnits", UNSET)

        verify = d.pop("verify", UNSET)

        hotel_id = d.pop("hotelId", UNSET)

        rate_plan_availability_batch_write_request_items_item = cls(
            dates=dates,
            rate_plan_id=rate_plan_id,
            property_id=property_id,
            channels=channels,
            price=price,
            occupancy_prices=occupancy_prices,
            currency=currency,
            min_nights=min_nights,
            max_nights=max_nights,
            min_nights_arrival=min_nights_arrival,
            max_nights_arrival=max_nights_arrival,
            min_advance_res=min_advance_res,
            max_advance_res=max_advance_res,
            closed_to_arrival=closed_to_arrival,
            closed_to_departure=closed_to_departure,
            available=available,
            closed=closed,
            available_units=available_units,
            verify=verify,
            hotel_id=hotel_id,
        )


        rate_plan_availability_batch_write_request_items_item.additional_properties = d
        return rate_plan_availability_batch_write_request_items_item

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
