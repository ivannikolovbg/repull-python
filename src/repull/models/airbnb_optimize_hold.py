from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.airbnb_optimize_hold_exclusive_channel import AirbnbOptimizeHoldExclusiveChannel
from ..models.airbnb_optimize_hold_release_reason_type_1 import AirbnbOptimizeHoldReleaseReasonType1
from ..models.airbnb_optimize_hold_release_reason_type_2_type_1 import AirbnbOptimizeHoldReleaseReasonType2Type1
from ..models.airbnb_optimize_hold_release_reason_type_3_type_1 import AirbnbOptimizeHoldReleaseReasonType3Type1
from ..models.airbnb_optimize_hold_status import AirbnbOptimizeHoldStatus
from typing import cast

if TYPE_CHECKING:
  from ..models.airbnb_optimize_hold_channel import AirbnbOptimizeHoldChannel
  from ..models.airbnb_optimize_period import AirbnbOptimizePeriod





T = TypeVar("T", bound="AirbnbOptimizeHold")



@_attrs_define
class AirbnbOptimizeHold:
    """ Nights kept for Airbnb by an opt-in: closed on every other channel while the booking period runs.

        Attributes:
            id (str):  Example: 812.
            listing_id (str):  Example: 12345.
            opportunity_id (None | str):
            exclusive_channel (AirbnbOptimizeHoldExclusiveChannel):
            nights (AirbnbOptimizePeriod): A range of dates, both ends included.
            booking_period (AirbnbOptimizePeriod): A range of dates, both ends included.
            status (AirbnbOptimizeHoldStatus):
            in_force (bool): Today (in the listing's timezone) is inside the booking period: the nights are closed on the
                other channels now.
            release_reason (AirbnbOptimizeHoldReleaseReasonType1 | AirbnbOptimizeHoldReleaseReasonType2Type1 |
                AirbnbOptimizeHoldReleaseReasonType3Type1 | None): Why the hold ended. Null while active.
            channels (list[AirbnbOptimizeHoldChannel]):
     """

    id: str
    listing_id: str
    opportunity_id: None | str
    exclusive_channel: AirbnbOptimizeHoldExclusiveChannel
    nights: AirbnbOptimizePeriod
    booking_period: AirbnbOptimizePeriod
    status: AirbnbOptimizeHoldStatus
    in_force: bool
    release_reason: AirbnbOptimizeHoldReleaseReasonType1 | AirbnbOptimizeHoldReleaseReasonType2Type1 | AirbnbOptimizeHoldReleaseReasonType3Type1 | None
    channels: list[AirbnbOptimizeHoldChannel]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.airbnb_optimize_hold_channel import AirbnbOptimizeHoldChannel
        from ..models.airbnb_optimize_period import AirbnbOptimizePeriod
        id = self.id

        listing_id = self.listing_id

        opportunity_id: None | str
        opportunity_id = self.opportunity_id

        exclusive_channel = self.exclusive_channel.value

        nights = self.nights.to_dict()

        booking_period = self.booking_period.to_dict()

        status = self.status.value

        in_force = self.in_force

        release_reason: None | str
        if isinstance(self.release_reason, AirbnbOptimizeHoldReleaseReasonType1):
            release_reason = self.release_reason.value
        elif isinstance(self.release_reason, AirbnbOptimizeHoldReleaseReasonType2Type1):
            release_reason = self.release_reason.value
        elif isinstance(self.release_reason, AirbnbOptimizeHoldReleaseReasonType3Type1):
            release_reason = self.release_reason.value
        else:
            release_reason = self.release_reason

        channels = []
        for channels_item_data in self.channels:
            channels_item = channels_item_data.to_dict()
            channels.append(channels_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "listingId": listing_id,
            "opportunityId": opportunity_id,
            "exclusiveChannel": exclusive_channel,
            "nights": nights,
            "bookingPeriod": booking_period,
            "status": status,
            "inForce": in_force,
            "releaseReason": release_reason,
            "channels": channels,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.airbnb_optimize_hold_channel import AirbnbOptimizeHoldChannel
        from ..models.airbnb_optimize_period import AirbnbOptimizePeriod
        d = dict(src_dict)
        id = d.pop("id")

        listing_id = d.pop("listingId")

        def _parse_opportunity_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        opportunity_id = _parse_opportunity_id(d.pop("opportunityId"))


        exclusive_channel = AirbnbOptimizeHoldExclusiveChannel(d.pop("exclusiveChannel"))




        nights = AirbnbOptimizePeriod.from_dict(d.pop("nights"))




        booking_period = AirbnbOptimizePeriod.from_dict(d.pop("bookingPeriod"))




        status = AirbnbOptimizeHoldStatus(d.pop("status"))




        in_force = d.pop("inForce")

        def _parse_release_reason(data: object) -> AirbnbOptimizeHoldReleaseReasonType1 | AirbnbOptimizeHoldReleaseReasonType2Type1 | AirbnbOptimizeHoldReleaseReasonType3Type1 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                release_reason_type_1 = AirbnbOptimizeHoldReleaseReasonType1(data)



                return release_reason_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                release_reason_type_2_type_1 = AirbnbOptimizeHoldReleaseReasonType2Type1(data)



                return release_reason_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                release_reason_type_3_type_1 = AirbnbOptimizeHoldReleaseReasonType3Type1(data)



                return release_reason_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AirbnbOptimizeHoldReleaseReasonType1 | AirbnbOptimizeHoldReleaseReasonType2Type1 | AirbnbOptimizeHoldReleaseReasonType3Type1 | None, data)

        release_reason = _parse_release_reason(d.pop("releaseReason"))


        channels = []
        _channels = d.pop("channels")
        for channels_item_data in (_channels):
            channels_item = AirbnbOptimizeHoldChannel.from_dict(channels_item_data)



            channels.append(channels_item)


        airbnb_optimize_hold = cls(
            id=id,
            listing_id=listing_id,
            opportunity_id=opportunity_id,
            exclusive_channel=exclusive_channel,
            nights=nights,
            booking_period=booking_period,
            status=status,
            in_force=in_force,
            release_reason=release_reason,
            channels=channels,
        )


        airbnb_optimize_hold.additional_properties = d
        return airbnb_optimize_hold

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
