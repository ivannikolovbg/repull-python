from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.reservation_update_response_stay_change_channel import ReservationUpdateResponseStayChangeChannel
from ..models.reservation_update_response_stay_change_channel_status_type_1 import ReservationUpdateResponseStayChangeChannelStatusType1
from ..models.reservation_update_response_stay_change_channel_status_type_2_type_1 import ReservationUpdateResponseStayChangeChannelStatusType2Type1
from ..models.reservation_update_response_stay_change_channel_status_type_3_type_1 import ReservationUpdateResponseStayChangeChannelStatusType3Type1
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.reservation_update_response_stay_change_released_type_0 import ReservationUpdateResponseStayChangeReleasedType0





T = TypeVar("T", bound="ReservationUpdateResponseStayChange")



@_attrs_define
class ReservationUpdateResponseStayChange:
    """ Present when the change was a Booking.com stay change (a checked-in Booking.com booking with `checkOut` and/or
    `total`): what Booking.com answered. Booking.com does not recount availability for a stay change, so Repull reprices
    and recounts the nights and pushes them to your channels (`released`).

        Attributes:
            channel (ReservationUpdateResponseStayChangeChannel | Unset):  Example: booking.
            channel_status (None | ReservationUpdateResponseStayChangeChannelStatusType1 |
                ReservationUpdateResponseStayChangeChannelStatusType2Type1 |
                ReservationUpdateResponseStayChangeChannelStatusType3Type1 | Unset): `ok` (done) or `enqueued` (Booking.com
                applies it shortly). Example: ok.
            ruid (None | str | Unset): `ruid` is Booking.com's id for the call — quote it to Booking.com support. Example:
                UmFuZG9tSVYkc2RlIyh9Yb.
            total (float | None | Unset): The new total sent to Booking.com. Example: 410.
            released (None | ReservationUpdateResponseStayChangeReleasedType0 | Unset): A no-show or a cancel for an invalid
                card frees the nights: where they were reopened. `null` when no nights changed.
     """

    channel: ReservationUpdateResponseStayChangeChannel | Unset = UNSET
    channel_status: None | ReservationUpdateResponseStayChangeChannelStatusType1 | ReservationUpdateResponseStayChangeChannelStatusType2Type1 | ReservationUpdateResponseStayChangeChannelStatusType3Type1 | Unset = UNSET
    ruid: None | str | Unset = UNSET
    total: float | None | Unset = UNSET
    released: None | ReservationUpdateResponseStayChangeReleasedType0 | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.reservation_update_response_stay_change_released_type_0 import ReservationUpdateResponseStayChangeReleasedType0
        channel: str | Unset = UNSET
        if not isinstance(self.channel, Unset):
            channel = self.channel.value


        channel_status: None | str | Unset
        if isinstance(self.channel_status, Unset):
            channel_status = UNSET
        elif isinstance(self.channel_status, ReservationUpdateResponseStayChangeChannelStatusType1):
            channel_status = self.channel_status.value
        elif isinstance(self.channel_status, ReservationUpdateResponseStayChangeChannelStatusType2Type1):
            channel_status = self.channel_status.value
        elif isinstance(self.channel_status, ReservationUpdateResponseStayChangeChannelStatusType3Type1):
            channel_status = self.channel_status.value
        else:
            channel_status = self.channel_status

        ruid: None | str | Unset
        if isinstance(self.ruid, Unset):
            ruid = UNSET
        else:
            ruid = self.ruid

        total: float | None | Unset
        if isinstance(self.total, Unset):
            total = UNSET
        else:
            total = self.total

        released: dict[str, Any] | None | Unset
        if isinstance(self.released, Unset):
            released = UNSET
        elif isinstance(self.released, ReservationUpdateResponseStayChangeReleasedType0):
            released = self.released.to_dict()
        else:
            released = self.released


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if channel is not UNSET:
            field_dict["channel"] = channel
        if channel_status is not UNSET:
            field_dict["channelStatus"] = channel_status
        if ruid is not UNSET:
            field_dict["ruid"] = ruid
        if total is not UNSET:
            field_dict["total"] = total
        if released is not UNSET:
            field_dict["released"] = released

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.reservation_update_response_stay_change_released_type_0 import ReservationUpdateResponseStayChangeReleasedType0
        d = dict(src_dict)
        _channel = d.pop("channel", UNSET)
        channel: ReservationUpdateResponseStayChangeChannel | Unset
        if isinstance(_channel,  Unset):
            channel = UNSET
        else:
            channel = ReservationUpdateResponseStayChangeChannel(_channel)




        def _parse_channel_status(data: object) -> None | ReservationUpdateResponseStayChangeChannelStatusType1 | ReservationUpdateResponseStayChangeChannelStatusType2Type1 | ReservationUpdateResponseStayChangeChannelStatusType3Type1 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                channel_status_type_1 = ReservationUpdateResponseStayChangeChannelStatusType1(data)



                return channel_status_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                channel_status_type_2_type_1 = ReservationUpdateResponseStayChangeChannelStatusType2Type1(data)



                return channel_status_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                channel_status_type_3_type_1 = ReservationUpdateResponseStayChangeChannelStatusType3Type1(data)



                return channel_status_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ReservationUpdateResponseStayChangeChannelStatusType1 | ReservationUpdateResponseStayChangeChannelStatusType2Type1 | ReservationUpdateResponseStayChangeChannelStatusType3Type1 | Unset, data)

        channel_status = _parse_channel_status(d.pop("channelStatus", UNSET))


        def _parse_ruid(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ruid = _parse_ruid(d.pop("ruid", UNSET))


        def _parse_total(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        total = _parse_total(d.pop("total", UNSET))


        def _parse_released(data: object) -> None | ReservationUpdateResponseStayChangeReleasedType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                released_type_0 = ReservationUpdateResponseStayChangeReleasedType0.from_dict(data)



                return released_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ReservationUpdateResponseStayChangeReleasedType0 | Unset, data)

        released = _parse_released(d.pop("released", UNSET))


        reservation_update_response_stay_change = cls(
            channel=channel,
            channel_status=channel_status,
            ruid=ruid,
            total=total,
            released=released,
        )


        reservation_update_response_stay_change.additional_properties = d
        return reservation_update_response_stay_change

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
