from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.occupancy_price import OccupancyPrice





T = TypeVar("T", bound="ChannelRatePlanNight")



@_attrs_define
class ChannelRatePlanNight:
    """ One rate plan on one night, as Booking.com holds it.

        Attributes:
            rate_plan_id (str): The id `PUT /v1/availability/{propertyId}` and `/v1/listings/{id}/rate-plans` take. Example:
                booking:69881241.
            price (float | None): Price for the rate plan's full occupancy. Example: 203.53.
            occupancy_prices (list[OccupancyPrice]): Prices Booking.com holds for other guest counts: the single-guest
                price, when one is set. Prices that come from the rate plan's occupancy rules are not listed here.
            closed (bool): The rate plan is not sold this night.
            min_nights (int | None): Minimum stay through this night. Null when none.
            max_nights (int | None):
            min_nights_arrival (int | None): Minimum stay for a stay arriving this night. Null when none.
            max_nights_arrival (int | None):
            closed_to_arrival (bool):
            closed_to_departure (bool):
            booked (int): Rooms booked on this rate plan this night.
     """

    rate_plan_id: str
    price: float | None
    occupancy_prices: list[OccupancyPrice]
    closed: bool
    min_nights: int | None
    max_nights: int | None
    min_nights_arrival: int | None
    max_nights_arrival: int | None
    closed_to_arrival: bool
    closed_to_departure: bool
    booked: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.occupancy_price import OccupancyPrice
        rate_plan_id = self.rate_plan_id

        price: float | None
        price = self.price

        occupancy_prices = []
        for occupancy_prices_item_data in self.occupancy_prices:
            occupancy_prices_item = occupancy_prices_item_data.to_dict()
            occupancy_prices.append(occupancy_prices_item)



        closed = self.closed

        min_nights: int | None
        min_nights = self.min_nights

        max_nights: int | None
        max_nights = self.max_nights

        min_nights_arrival: int | None
        min_nights_arrival = self.min_nights_arrival

        max_nights_arrival: int | None
        max_nights_arrival = self.max_nights_arrival

        closed_to_arrival = self.closed_to_arrival

        closed_to_departure = self.closed_to_departure

        booked = self.booked


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "ratePlanId": rate_plan_id,
            "price": price,
            "occupancyPrices": occupancy_prices,
            "closed": closed,
            "minNights": min_nights,
            "maxNights": max_nights,
            "minNightsArrival": min_nights_arrival,
            "maxNightsArrival": max_nights_arrival,
            "closedToArrival": closed_to_arrival,
            "closedToDeparture": closed_to_departure,
            "booked": booked,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.occupancy_price import OccupancyPrice
        d = dict(src_dict)
        rate_plan_id = d.pop("ratePlanId")

        def _parse_price(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        price = _parse_price(d.pop("price"))


        occupancy_prices = []
        _occupancy_prices = d.pop("occupancyPrices")
        for occupancy_prices_item_data in (_occupancy_prices):
            occupancy_prices_item = OccupancyPrice.from_dict(occupancy_prices_item_data)



            occupancy_prices.append(occupancy_prices_item)


        closed = d.pop("closed")

        def _parse_min_nights(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        min_nights = _parse_min_nights(d.pop("minNights"))


        def _parse_max_nights(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        max_nights = _parse_max_nights(d.pop("maxNights"))


        def _parse_min_nights_arrival(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        min_nights_arrival = _parse_min_nights_arrival(d.pop("minNightsArrival"))


        def _parse_max_nights_arrival(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        max_nights_arrival = _parse_max_nights_arrival(d.pop("maxNightsArrival"))


        closed_to_arrival = d.pop("closedToArrival")

        closed_to_departure = d.pop("closedToDeparture")

        booked = d.pop("booked")

        channel_rate_plan_night = cls(
            rate_plan_id=rate_plan_id,
            price=price,
            occupancy_prices=occupancy_prices,
            closed=closed,
            min_nights=min_nights,
            max_nights=max_nights,
            min_nights_arrival=min_nights_arrival,
            max_nights_arrival=max_nights_arrival,
            closed_to_arrival=closed_to_arrival,
            closed_to_departure=closed_to_departure,
            booked=booked,
        )


        channel_rate_plan_night.additional_properties = d
        return channel_rate_plan_night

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
