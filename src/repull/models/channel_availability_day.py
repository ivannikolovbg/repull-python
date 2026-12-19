from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from dateutil.parser import isoparse
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.channel_rate_plan_night import ChannelRatePlanNight





T = TypeVar("T", bound="ChannelAvailabilityDay")



@_attrs_define
class ChannelAvailabilityDay:
    """ One night of one Booking.com room. `price`, `minNights`, `maxNights`, `closedToArrival` and `closedToDeparture` are
    those of the lead rate plan: the cheapest open one, or the first when none is open. `rates` has every rate plan.

        Attributes:
            date (datetime.date):
            available (bool): The room is open, has rooms to sell, and at least one rate plan is open.
            price (float | None): The lead rate plan's price. Null when Booking.com reports none.
            min_nights (int):
            available_units (int): Rooms left to sell when `available`, else 0.
            max_nights (int | None):
            closed_to_arrival (bool):
            closed_to_departure (bool):
            rooms_to_sell (int): Rooms Booking.com has left to sell. On a per-rate read (`room_level=false`) Booking.com's
                own figure is less reliable.
            booked (int): Rooms booked this night, across rate plans.
            rates (list[ChannelRatePlanNight]):
     """

    date: datetime.date
    available: bool
    price: float | None
    min_nights: int
    available_units: int
    max_nights: int | None
    closed_to_arrival: bool
    closed_to_departure: bool
    rooms_to_sell: int
    booked: int
    rates: list[ChannelRatePlanNight]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.channel_rate_plan_night import ChannelRatePlanNight
        date = self.date.isoformat()

        available = self.available

        price: float | None
        price = self.price

        min_nights = self.min_nights

        available_units = self.available_units

        max_nights: int | None
        max_nights = self.max_nights

        closed_to_arrival = self.closed_to_arrival

        closed_to_departure = self.closed_to_departure

        rooms_to_sell = self.rooms_to_sell

        booked = self.booked

        rates = []
        for rates_item_data in self.rates:
            rates_item = rates_item_data.to_dict()
            rates.append(rates_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "date": date,
            "available": available,
            "price": price,
            "minNights": min_nights,
            "availableUnits": available_units,
            "maxNights": max_nights,
            "closedToArrival": closed_to_arrival,
            "closedToDeparture": closed_to_departure,
            "roomsToSell": rooms_to_sell,
            "booked": booked,
            "rates": rates,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.channel_rate_plan_night import ChannelRatePlanNight
        d = dict(src_dict)
        date = isoparse(d.pop("date")).date()




        available = d.pop("available")

        def _parse_price(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        price = _parse_price(d.pop("price"))


        min_nights = d.pop("minNights")

        available_units = d.pop("availableUnits")

        def _parse_max_nights(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        max_nights = _parse_max_nights(d.pop("maxNights"))


        closed_to_arrival = d.pop("closedToArrival")

        closed_to_departure = d.pop("closedToDeparture")

        rooms_to_sell = d.pop("roomsToSell")

        booked = d.pop("booked")

        rates = []
        _rates = d.pop("rates")
        for rates_item_data in (_rates):
            rates_item = ChannelRatePlanNight.from_dict(rates_item_data)



            rates.append(rates_item)


        channel_availability_day = cls(
            date=date,
            available=available,
            price=price,
            min_nights=min_nights,
            available_units=available_units,
            max_nights=max_nights,
            closed_to_arrival=closed_to_arrival,
            closed_to_departure=closed_to_departure,
            rooms_to_sell=rooms_to_sell,
            booked=booked,
            rates=rates,
        )


        channel_availability_day.additional_properties = d
        return channel_availability_day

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
