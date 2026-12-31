from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.airbnb_optimize_window_object_channel import AirbnbOptimizeWindowObjectChannel
from typing import cast

if TYPE_CHECKING:
  from ..models.airbnb_optimize_period import AirbnbOptimizePeriod





T = TypeVar("T", bound="AirbnbOptimizeWindowObject")



@_attrs_define
class AirbnbOptimizeWindowObject:
    """ The hold an Optimize for Airbnb window event is about: nights kept for Airbnb during a booking period. Read the
    listing's holds with `GET /v1/channels/airbnb/listings/{id}/optimize`.

        Attributes:
            id (str): The hold id (`holds[].id`). Example: 812.
            listing_id (str):  Example: 12345.
            opportunity_id (None | str):
            channel (AirbnbOptimizeWindowObjectChannel): The channel the nights sell on during the window.
            nights (AirbnbOptimizePeriod): A range of dates, both ends included.
            booking_period (AirbnbOptimizePeriod): A range of dates, both ends included.
     """

    id: str
    listing_id: str
    opportunity_id: None | str
    channel: AirbnbOptimizeWindowObjectChannel
    nights: AirbnbOptimizePeriod
    booking_period: AirbnbOptimizePeriod
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.airbnb_optimize_period import AirbnbOptimizePeriod
        id = self.id

        listing_id = self.listing_id

        opportunity_id: None | str
        opportunity_id = self.opportunity_id

        channel = self.channel.value

        nights = self.nights.to_dict()

        booking_period = self.booking_period.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "listingId": listing_id,
            "opportunityId": opportunity_id,
            "channel": channel,
            "nights": nights,
            "bookingPeriod": booking_period,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.airbnb_optimize_period import AirbnbOptimizePeriod
        d = dict(src_dict)
        id = d.pop("id")

        listing_id = d.pop("listingId")

        def _parse_opportunity_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        opportunity_id = _parse_opportunity_id(d.pop("opportunityId"))


        channel = AirbnbOptimizeWindowObjectChannel(d.pop("channel"))




        nights = AirbnbOptimizePeriod.from_dict(d.pop("nights"))




        booking_period = AirbnbOptimizePeriod.from_dict(d.pop("bookingPeriod"))




        airbnb_optimize_window_object = cls(
            id=id,
            listing_id=listing_id,
            opportunity_id=opportunity_id,
            channel=channel,
            nights=nights,
            booking_period=booking_period,
        )


        airbnb_optimize_window_object.additional_properties = d
        return airbnb_optimize_window_object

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
