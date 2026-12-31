from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.channel_availability_channel import ChannelAvailabilityChannel
from ..models.channel_availability_source import ChannelAvailabilitySource
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.channel_availability_channel_data import ChannelAvailabilityChannelData
  from ..models.channel_availability_day import ChannelAvailabilityDay
  from ..models.property_availability_coverage import PropertyAvailabilityCoverage





T = TypeVar("T", bound="ChannelAvailability")



@_attrs_define
class ChannelAvailability:
    """ `GET /v1/availability/{propertyId}?source=channel`: the calendar Booking.com holds right now for the listing's room,
    read live (one Booking.com call per 31 days of the window — Booking.com answers at most 31 days per read). Each day
    has the same fields as the stored calendar, plus `roomsToSell`, `booked` and one entry per rate plan in `rates`.

        Attributes:
            property_id (str):  Example: 12345.
            currency (None | str): The listing's currency. Booking.com prices are in the Booking.com property's currency.
                Example: EUR.
            source (ChannelAvailabilitySource):
            channel (ChannelAvailabilityChannel):
            hotel_id (str): The Booking.com property id. Example: 12340002.
            room_id (str): The Booking.com room id this listing is mapped to. Example: 1234000201.
            days (list[ChannelAvailabilityDay]):
            coverage (PropertyAvailabilityCoverage): How much of the requested window we actually hold calendar data for.
                Read this before treating an absent date as bookable — absence means "no data", not "available".
            channel_data (ChannelAvailabilityChannelData | Unset): Only with `include=channel_data`: Booking.com's answer as
                it came (`booking`), field names unchanged.
     """

    property_id: str
    currency: None | str
    source: ChannelAvailabilitySource
    channel: ChannelAvailabilityChannel
    hotel_id: str
    room_id: str
    days: list[ChannelAvailabilityDay]
    coverage: PropertyAvailabilityCoverage
    channel_data: ChannelAvailabilityChannelData | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.channel_availability_channel_data import ChannelAvailabilityChannelData
        from ..models.channel_availability_day import ChannelAvailabilityDay
        from ..models.property_availability_coverage import PropertyAvailabilityCoverage
        property_id = self.property_id

        currency: None | str
        currency = self.currency

        source = self.source.value

        channel = self.channel.value

        hotel_id = self.hotel_id

        room_id = self.room_id

        days = []
        for days_item_data in self.days:
            days_item = days_item_data.to_dict()
            days.append(days_item)



        coverage = self.coverage.to_dict()

        channel_data: dict[str, Any] | Unset = UNSET
        if not isinstance(self.channel_data, Unset):
            channel_data = self.channel_data.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "propertyId": property_id,
            "currency": currency,
            "source": source,
            "channel": channel,
            "hotelId": hotel_id,
            "roomId": room_id,
            "days": days,
            "coverage": coverage,
        })
        if channel_data is not UNSET:
            field_dict["channelData"] = channel_data

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.channel_availability_channel_data import ChannelAvailabilityChannelData
        from ..models.channel_availability_day import ChannelAvailabilityDay
        from ..models.property_availability_coverage import PropertyAvailabilityCoverage
        d = dict(src_dict)
        property_id = d.pop("propertyId")

        def _parse_currency(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        currency = _parse_currency(d.pop("currency"))


        source = ChannelAvailabilitySource(d.pop("source"))




        channel = ChannelAvailabilityChannel(d.pop("channel"))




        hotel_id = d.pop("hotelId")

        room_id = d.pop("roomId")

        days = []
        _days = d.pop("days")
        for days_item_data in (_days):
            days_item = ChannelAvailabilityDay.from_dict(days_item_data)



            days.append(days_item)


        coverage = PropertyAvailabilityCoverage.from_dict(d.pop("coverage"))




        _channel_data = d.pop("channelData", UNSET)
        channel_data: ChannelAvailabilityChannelData | Unset
        if isinstance(_channel_data,  Unset):
            channel_data = UNSET
        else:
            channel_data = ChannelAvailabilityChannelData.from_dict(_channel_data)




        channel_availability = cls(
            property_id=property_id,
            currency=currency,
            source=source,
            channel=channel,
            hotel_id=hotel_id,
            room_id=room_id,
            days=days,
            coverage=coverage,
            channel_data=channel_data,
        )


        channel_availability.additional_properties = d
        return channel_availability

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
