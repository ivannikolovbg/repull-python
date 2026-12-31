from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.report_guest_misconduct_response_200_action import ReportGuestMisconductResponse200Action
from ..models.report_guest_misconduct_response_200_channel import ReportGuestMisconductResponse200Channel
from ..models.report_guest_misconduct_response_200_channel_status_type_1 import ReportGuestMisconductResponse200ChannelStatusType1
from ..models.report_guest_misconduct_response_200_channel_status_type_2_type_1 import ReportGuestMisconductResponse200ChannelStatusType2Type1
from ..models.report_guest_misconduct_response_200_channel_status_type_3_type_1 import ReportGuestMisconductResponse200ChannelStatusType3Type1
from ..models.report_guest_misconduct_response_200_status import ReportGuestMisconductResponse200Status
from dateutil.parser import isoparse
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.report_guest_misconduct_response_200_released_type_0 import ReportGuestMisconductResponse200ReleasedType0





T = TypeVar("T", bound="ReportGuestMisconductResponse200")



@_attrs_define
class ReportGuestMisconductResponse200:
    """ What was reported, and what the channel answered. The same keys for every report; a key that does not apply to the
    action is `null`.

        Attributes:
            id (str): The Repull reservation id. Example: 987602.
            confirmation_code (None | str):  Example: 4312338472.
            listing_id (None | str):  Example: 12345.
            channel (ReportGuestMisconductResponse200Channel): The channel the report went to. Example: booking.
            action (ReportGuestMisconductResponse200Action): What was reported. `cancel_invalid_card`: the booking was
                cancelled because the card is invalid (`POST …/invalid-card` with `cancel: true`). Example: no_show.
            status (ReportGuestMisconductResponse200Status): `reported`: the channel took the report. `cancelled`: the
                channel cancelled the booking (a cancel for an invalid card). After a no-show the reservation itself reads
                `status: cancelled`, `statusDetail: no_show`. Example: reported.
            channel_status (None | ReportGuestMisconductResponse200ChannelStatusType1 |
                ReportGuestMisconductResponse200ChannelStatusType2Type1 |
                ReportGuestMisconductResponse200ChannelStatusType3Type1): Booking.com's answer: `ok` (done) or `enqueued`
                (accepted; Booking.com applies it shortly). Expedia: `ok`. Example: enqueued.
            ruid (None | str): `ruid` is Booking.com's id for the call — quote it to Booking.com support. `null` on Expedia.
                Example: UmFuZG9tSVYkc2RlIyh9Yb.
            reported_at (datetime.datetime | None):  Example: 2026-12-14T19:00:00.000Z.
            waived_fees (bool | None): No-show on Booking.com: whether the no-show fee was waived (Booking.com then charges
                no commission for the booking). `null` for other reports.
            rooms (list[str] | None): No-show on Booking.com: the room reservation ids reported, when not the whole
                reservation. `null` = the whole reservation.
            released (None | ReportGuestMisconductResponse200ReleasedType0): A no-show or a cancel for an invalid card frees
                the nights: where they were reopened. `null` when no nights changed.
     """

    id: str
    confirmation_code: None | str
    listing_id: None | str
    channel: ReportGuestMisconductResponse200Channel
    action: ReportGuestMisconductResponse200Action
    status: ReportGuestMisconductResponse200Status
    channel_status: None | ReportGuestMisconductResponse200ChannelStatusType1 | ReportGuestMisconductResponse200ChannelStatusType2Type1 | ReportGuestMisconductResponse200ChannelStatusType3Type1
    ruid: None | str
    reported_at: datetime.datetime | None
    waived_fees: bool | None
    rooms: list[str] | None
    released: None | ReportGuestMisconductResponse200ReleasedType0
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.report_guest_misconduct_response_200_released_type_0 import ReportGuestMisconductResponse200ReleasedType0
        id = self.id

        confirmation_code: None | str
        confirmation_code = self.confirmation_code

        listing_id: None | str
        listing_id = self.listing_id

        channel = self.channel.value

        action = self.action.value

        status = self.status.value

        channel_status: None | str
        if isinstance(self.channel_status, ReportGuestMisconductResponse200ChannelStatusType1):
            channel_status = self.channel_status.value
        elif isinstance(self.channel_status, ReportGuestMisconductResponse200ChannelStatusType2Type1):
            channel_status = self.channel_status.value
        elif isinstance(self.channel_status, ReportGuestMisconductResponse200ChannelStatusType3Type1):
            channel_status = self.channel_status.value
        else:
            channel_status = self.channel_status

        ruid: None | str
        ruid = self.ruid

        reported_at: None | str
        if isinstance(self.reported_at, datetime.datetime):
            reported_at = self.reported_at.isoformat()
        else:
            reported_at = self.reported_at

        waived_fees: bool | None
        waived_fees = self.waived_fees

        rooms: list[str] | None
        if isinstance(self.rooms, list):
            rooms = self.rooms


        else:
            rooms = self.rooms

        released: dict[str, Any] | None
        if isinstance(self.released, ReportGuestMisconductResponse200ReleasedType0):
            released = self.released.to_dict()
        else:
            released = self.released


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "confirmationCode": confirmation_code,
            "listingId": listing_id,
            "channel": channel,
            "action": action,
            "status": status,
            "channelStatus": channel_status,
            "ruid": ruid,
            "reportedAt": reported_at,
            "waivedFees": waived_fees,
            "rooms": rooms,
            "released": released,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.report_guest_misconduct_response_200_released_type_0 import ReportGuestMisconductResponse200ReleasedType0
        d = dict(src_dict)
        id = d.pop("id")

        def _parse_confirmation_code(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        confirmation_code = _parse_confirmation_code(d.pop("confirmationCode"))


        def _parse_listing_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        listing_id = _parse_listing_id(d.pop("listingId"))


        channel = ReportGuestMisconductResponse200Channel(d.pop("channel"))




        action = ReportGuestMisconductResponse200Action(d.pop("action"))




        status = ReportGuestMisconductResponse200Status(d.pop("status"))




        def _parse_channel_status(data: object) -> None | ReportGuestMisconductResponse200ChannelStatusType1 | ReportGuestMisconductResponse200ChannelStatusType2Type1 | ReportGuestMisconductResponse200ChannelStatusType3Type1:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                channel_status_type_1 = ReportGuestMisconductResponse200ChannelStatusType1(data)



                return channel_status_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                channel_status_type_2_type_1 = ReportGuestMisconductResponse200ChannelStatusType2Type1(data)



                return channel_status_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                channel_status_type_3_type_1 = ReportGuestMisconductResponse200ChannelStatusType3Type1(data)



                return channel_status_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ReportGuestMisconductResponse200ChannelStatusType1 | ReportGuestMisconductResponse200ChannelStatusType2Type1 | ReportGuestMisconductResponse200ChannelStatusType3Type1, data)

        channel_status = _parse_channel_status(d.pop("channelStatus"))


        def _parse_ruid(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        ruid = _parse_ruid(d.pop("ruid"))


        def _parse_reported_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                reported_at_type_0 = isoparse(data)



                return reported_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        reported_at = _parse_reported_at(d.pop("reportedAt"))


        def _parse_waived_fees(data: object) -> bool | None:
            if data is None:
                return data
            return cast(bool | None, data)

        waived_fees = _parse_waived_fees(d.pop("waivedFees"))


        def _parse_rooms(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                rooms_type_0 = cast(list[str], data)

                return rooms_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        rooms = _parse_rooms(d.pop("rooms"))


        def _parse_released(data: object) -> None | ReportGuestMisconductResponse200ReleasedType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                released_type_0 = ReportGuestMisconductResponse200ReleasedType0.from_dict(data)



                return released_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ReportGuestMisconductResponse200ReleasedType0, data)

        released = _parse_released(d.pop("released"))


        report_guest_misconduct_response_200 = cls(
            id=id,
            confirmation_code=confirmation_code,
            listing_id=listing_id,
            channel=channel,
            action=action,
            status=status,
            channel_status=channel_status,
            ruid=ruid,
            reported_at=reported_at,
            waived_fees=waived_fees,
            rooms=rooms,
            released=released,
        )


        report_guest_misconduct_response_200.additional_properties = d
        return report_guest_misconduct_response_200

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
