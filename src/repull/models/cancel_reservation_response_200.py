from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.cancel_reservation_response_200_cancelled_in import CancelReservationResponse200CancelledIn
from ..models.cancel_reservation_response_200_reason_code import CancelReservationResponse200ReasonCode
from ..models.cancel_reservation_response_200_status import CancelReservationResponse200Status
from ..models.cancel_reservation_response_200_would_cancel_in_type_1 import CancelReservationResponse200WouldCancelInType1
from ..models.cancel_reservation_response_200_would_cancel_in_type_2_type_1 import CancelReservationResponse200WouldCancelInType2Type1
from ..models.cancel_reservation_response_200_would_cancel_in_type_3_type_1 import CancelReservationResponse200WouldCancelInType3Type1
from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.cancel_reservation_response_200_channel_booking import CancelReservationResponse200ChannelBooking
  from ..models.cancel_reservation_response_200_host_penalty_type_0 import CancelReservationResponse200HostPenaltyType0
  from ..models.cancel_reservation_response_200_payout_at_stake import CancelReservationResponse200PayoutAtStake
  from ..models.cancel_reservation_response_200_refusal_type_0 import CancelReservationResponse200RefusalType0
  from ..models.reservation_pms_outcome import ReservationPmsOutcome





T = TypeVar("T", bound="CancelReservationResponse200")



@_attrs_define
class CancelReservationResponse200:
    """ 
        Attributes:
            id (str | Unset):
            confirmation_code (None | str | Unset):
            listing_id (None | str | Unset):
            status (CancelReservationResponse200Status | Unset): `cancelled`, or — on a host cancellation on Airbnb
                (`cancelledIn: "airbnb"`) — `cancellation_requested`: Airbnb took it and the reservation reads `cancelled` once
                Airbnb's notification lands.
            channel_cancelled (bool | Unset): With `cancelledIn: "airbnb"`: the channel accepted the cancellation.
            check_in (datetime.date | None | Unset):
            check_out (datetime.date | None | Unset):
            updated_at (None | str | Unset):
            already_cancelled (bool | Unset): Present and true when the reservation was already cancelled.
            cancelled_in (CancelReservationResponse200CancelledIn | Unset): `repull`: cancelled in Repull (a direct, website
                or owner booking, or a channel booking with `scope: "repull"`). `airbnb`: cancelled on Airbnb as the host
                (`reasonCode`); the reservation reads `cancelled` once Airbnb's notification lands. Absent when it was cancelled
                in a PMS (`pms`).
            reason_code (CancelReservationResponse200ReasonCode | Unset): With `cancelledIn: "airbnb"`, and on a dry run
                that sent one: the reason sent to Airbnb.
            channel_status (None | str | Unset): With `cancelledIn: "airbnb"`: the status Airbnb gave in its answer (e.g.
                `cancelled_by_host`), or null when it gave none. Example: cancelled_by_host.
            dry_run (bool | Unset): Present (true) on a dry run: nothing was changed. The fields below then describe what
                would happen; `status`, `listingId`, `checkIn`, `checkOut` and `updatedAt` are absent.
            would_cancel_in (CancelReservationResponse200WouldCancelInType1 |
                CancelReservationResponse200WouldCancelInType2Type1 | CancelReservationResponse200WouldCancelInType3Type1 | None
                | Unset): Dry run: where it would be cancelled; null when it would be refused (`refusal`) or is already
                cancelled.
            refusal (CancelReservationResponse200RefusalType0 | None | Unset): Dry run: the error the real call would
                answer, or null.
            channel (None | str | Unset): Dry run: the reservation's channel (`airbnb`, `booking`, `vrbo`, `direct`, …).
                Example: airbnb.
            cancellation_policy (None | str | Unset): Dry run: the booking's cancellation policy as the channel stated it.
                Example: firm.
            payout_at_stake (CancelReservationResponse200PayoutAtStake | Unset): Dry run: what this booking pays you now.
                Airbnb: from Airbnb's current pricing snapshot (the highest version — never a pending alteration's).
            host_penalty (CancelReservationResponse200HostPenaltyType0 | None | Unset): Dry run: always null. Airbnb does
                not preview the host cancellation penalty.
            note (str | Unset): Dry run: what the preview means, in words.
            channel_booking (CancelReservationResponse200ChannelBooking | Unset): Only with `scope: "repull"` on a channel
                booking: what happened on the channels.
            pms (ReservationPmsOutcome | Unset): Present when the write was made in a PMS: what the PMS applied. `partial:
                true` means the booking exists in the PMS but the steps in `failedSections` (e.g. notes, a tentative state) did
                not apply — do not create it again.
     """

    id: str | Unset = UNSET
    confirmation_code: None | str | Unset = UNSET
    listing_id: None | str | Unset = UNSET
    status: CancelReservationResponse200Status | Unset = UNSET
    channel_cancelled: bool | Unset = UNSET
    check_in: datetime.date | None | Unset = UNSET
    check_out: datetime.date | None | Unset = UNSET
    updated_at: None | str | Unset = UNSET
    already_cancelled: bool | Unset = UNSET
    cancelled_in: CancelReservationResponse200CancelledIn | Unset = UNSET
    reason_code: CancelReservationResponse200ReasonCode | Unset = UNSET
    channel_status: None | str | Unset = UNSET
    dry_run: bool | Unset = UNSET
    would_cancel_in: CancelReservationResponse200WouldCancelInType1 | CancelReservationResponse200WouldCancelInType2Type1 | CancelReservationResponse200WouldCancelInType3Type1 | None | Unset = UNSET
    refusal: CancelReservationResponse200RefusalType0 | None | Unset = UNSET
    channel: None | str | Unset = UNSET
    cancellation_policy: None | str | Unset = UNSET
    payout_at_stake: CancelReservationResponse200PayoutAtStake | Unset = UNSET
    host_penalty: CancelReservationResponse200HostPenaltyType0 | None | Unset = UNSET
    note: str | Unset = UNSET
    channel_booking: CancelReservationResponse200ChannelBooking | Unset = UNSET
    pms: ReservationPmsOutcome | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.cancel_reservation_response_200_channel_booking import CancelReservationResponse200ChannelBooking
        from ..models.cancel_reservation_response_200_host_penalty_type_0 import CancelReservationResponse200HostPenaltyType0
        from ..models.cancel_reservation_response_200_payout_at_stake import CancelReservationResponse200PayoutAtStake
        from ..models.cancel_reservation_response_200_refusal_type_0 import CancelReservationResponse200RefusalType0
        from ..models.reservation_pms_outcome import ReservationPmsOutcome
        id = self.id

        confirmation_code: None | str | Unset
        if isinstance(self.confirmation_code, Unset):
            confirmation_code = UNSET
        else:
            confirmation_code = self.confirmation_code

        listing_id: None | str | Unset
        if isinstance(self.listing_id, Unset):
            listing_id = UNSET
        else:
            listing_id = self.listing_id

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value


        channel_cancelled = self.channel_cancelled

        check_in: None | str | Unset
        if isinstance(self.check_in, Unset):
            check_in = UNSET
        elif isinstance(self.check_in, datetime.date):
            check_in = self.check_in.isoformat()
        else:
            check_in = self.check_in

        check_out: None | str | Unset
        if isinstance(self.check_out, Unset):
            check_out = UNSET
        elif isinstance(self.check_out, datetime.date):
            check_out = self.check_out.isoformat()
        else:
            check_out = self.check_out

        updated_at: None | str | Unset
        if isinstance(self.updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = self.updated_at

        already_cancelled = self.already_cancelled

        cancelled_in: str | Unset = UNSET
        if not isinstance(self.cancelled_in, Unset):
            cancelled_in = self.cancelled_in.value


        reason_code: str | Unset = UNSET
        if not isinstance(self.reason_code, Unset):
            reason_code = self.reason_code.value


        channel_status: None | str | Unset
        if isinstance(self.channel_status, Unset):
            channel_status = UNSET
        else:
            channel_status = self.channel_status

        dry_run = self.dry_run

        would_cancel_in: None | str | Unset
        if isinstance(self.would_cancel_in, Unset):
            would_cancel_in = UNSET
        elif isinstance(self.would_cancel_in, CancelReservationResponse200WouldCancelInType1):
            would_cancel_in = self.would_cancel_in.value
        elif isinstance(self.would_cancel_in, CancelReservationResponse200WouldCancelInType2Type1):
            would_cancel_in = self.would_cancel_in.value
        elif isinstance(self.would_cancel_in, CancelReservationResponse200WouldCancelInType3Type1):
            would_cancel_in = self.would_cancel_in.value
        else:
            would_cancel_in = self.would_cancel_in

        refusal: dict[str, Any] | None | Unset
        if isinstance(self.refusal, Unset):
            refusal = UNSET
        elif isinstance(self.refusal, CancelReservationResponse200RefusalType0):
            refusal = self.refusal.to_dict()
        else:
            refusal = self.refusal

        channel: None | str | Unset
        if isinstance(self.channel, Unset):
            channel = UNSET
        else:
            channel = self.channel

        cancellation_policy: None | str | Unset
        if isinstance(self.cancellation_policy, Unset):
            cancellation_policy = UNSET
        else:
            cancellation_policy = self.cancellation_policy

        payout_at_stake: dict[str, Any] | Unset = UNSET
        if not isinstance(self.payout_at_stake, Unset):
            payout_at_stake = self.payout_at_stake.to_dict()

        host_penalty: dict[str, Any] | None | Unset
        if isinstance(self.host_penalty, Unset):
            host_penalty = UNSET
        elif isinstance(self.host_penalty, CancelReservationResponse200HostPenaltyType0):
            host_penalty = self.host_penalty.to_dict()
        else:
            host_penalty = self.host_penalty

        note = self.note

        channel_booking: dict[str, Any] | Unset = UNSET
        if not isinstance(self.channel_booking, Unset):
            channel_booking = self.channel_booking.to_dict()

        pms: dict[str, Any] | Unset = UNSET
        if not isinstance(self.pms, Unset):
            pms = self.pms.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if confirmation_code is not UNSET:
            field_dict["confirmationCode"] = confirmation_code
        if listing_id is not UNSET:
            field_dict["listingId"] = listing_id
        if status is not UNSET:
            field_dict["status"] = status
        if channel_cancelled is not UNSET:
            field_dict["channelCancelled"] = channel_cancelled
        if check_in is not UNSET:
            field_dict["checkIn"] = check_in
        if check_out is not UNSET:
            field_dict["checkOut"] = check_out
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at
        if already_cancelled is not UNSET:
            field_dict["alreadyCancelled"] = already_cancelled
        if cancelled_in is not UNSET:
            field_dict["cancelledIn"] = cancelled_in
        if reason_code is not UNSET:
            field_dict["reasonCode"] = reason_code
        if channel_status is not UNSET:
            field_dict["channelStatus"] = channel_status
        if dry_run is not UNSET:
            field_dict["dryRun"] = dry_run
        if would_cancel_in is not UNSET:
            field_dict["wouldCancelIn"] = would_cancel_in
        if refusal is not UNSET:
            field_dict["refusal"] = refusal
        if channel is not UNSET:
            field_dict["channel"] = channel
        if cancellation_policy is not UNSET:
            field_dict["cancellationPolicy"] = cancellation_policy
        if payout_at_stake is not UNSET:
            field_dict["payoutAtStake"] = payout_at_stake
        if host_penalty is not UNSET:
            field_dict["hostPenalty"] = host_penalty
        if note is not UNSET:
            field_dict["note"] = note
        if channel_booking is not UNSET:
            field_dict["channelBooking"] = channel_booking
        if pms is not UNSET:
            field_dict["pms"] = pms

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.cancel_reservation_response_200_channel_booking import CancelReservationResponse200ChannelBooking
        from ..models.cancel_reservation_response_200_host_penalty_type_0 import CancelReservationResponse200HostPenaltyType0
        from ..models.cancel_reservation_response_200_payout_at_stake import CancelReservationResponse200PayoutAtStake
        from ..models.cancel_reservation_response_200_refusal_type_0 import CancelReservationResponse200RefusalType0
        from ..models.reservation_pms_outcome import ReservationPmsOutcome
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        def _parse_confirmation_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        confirmation_code = _parse_confirmation_code(d.pop("confirmationCode", UNSET))


        def _parse_listing_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        listing_id = _parse_listing_id(d.pop("listingId", UNSET))


        _status = d.pop("status", UNSET)
        status: CancelReservationResponse200Status | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = CancelReservationResponse200Status(_status)




        channel_cancelled = d.pop("channelCancelled", UNSET)

        def _parse_check_in(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                check_in_type_0 = isoparse(data).date()



                return check_in_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        check_in = _parse_check_in(d.pop("checkIn", UNSET))


        def _parse_check_out(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                check_out_type_0 = isoparse(data).date()



                return check_out_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        check_out = _parse_check_out(d.pop("checkOut", UNSET))


        def _parse_updated_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        updated_at = _parse_updated_at(d.pop("updatedAt", UNSET))


        already_cancelled = d.pop("alreadyCancelled", UNSET)

        _cancelled_in = d.pop("cancelledIn", UNSET)
        cancelled_in: CancelReservationResponse200CancelledIn | Unset
        if isinstance(_cancelled_in,  Unset):
            cancelled_in = UNSET
        else:
            cancelled_in = CancelReservationResponse200CancelledIn(_cancelled_in)




        _reason_code = d.pop("reasonCode", UNSET)
        reason_code: CancelReservationResponse200ReasonCode | Unset
        if isinstance(_reason_code,  Unset):
            reason_code = UNSET
        else:
            reason_code = CancelReservationResponse200ReasonCode(_reason_code)




        def _parse_channel_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        channel_status = _parse_channel_status(d.pop("channelStatus", UNSET))


        dry_run = d.pop("dryRun", UNSET)

        def _parse_would_cancel_in(data: object) -> CancelReservationResponse200WouldCancelInType1 | CancelReservationResponse200WouldCancelInType2Type1 | CancelReservationResponse200WouldCancelInType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                would_cancel_in_type_1 = CancelReservationResponse200WouldCancelInType1(data)



                return would_cancel_in_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                would_cancel_in_type_2_type_1 = CancelReservationResponse200WouldCancelInType2Type1(data)



                return would_cancel_in_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                would_cancel_in_type_3_type_1 = CancelReservationResponse200WouldCancelInType3Type1(data)



                return would_cancel_in_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CancelReservationResponse200WouldCancelInType1 | CancelReservationResponse200WouldCancelInType2Type1 | CancelReservationResponse200WouldCancelInType3Type1 | None | Unset, data)

        would_cancel_in = _parse_would_cancel_in(d.pop("wouldCancelIn", UNSET))


        def _parse_refusal(data: object) -> CancelReservationResponse200RefusalType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                refusal_type_0 = CancelReservationResponse200RefusalType0.from_dict(data)



                return refusal_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CancelReservationResponse200RefusalType0 | None | Unset, data)

        refusal = _parse_refusal(d.pop("refusal", UNSET))


        def _parse_channel(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        channel = _parse_channel(d.pop("channel", UNSET))


        def _parse_cancellation_policy(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cancellation_policy = _parse_cancellation_policy(d.pop("cancellationPolicy", UNSET))


        _payout_at_stake = d.pop("payoutAtStake", UNSET)
        payout_at_stake: CancelReservationResponse200PayoutAtStake | Unset
        if isinstance(_payout_at_stake,  Unset):
            payout_at_stake = UNSET
        else:
            payout_at_stake = CancelReservationResponse200PayoutAtStake.from_dict(_payout_at_stake)




        def _parse_host_penalty(data: object) -> CancelReservationResponse200HostPenaltyType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                host_penalty_type_0 = CancelReservationResponse200HostPenaltyType0.from_dict(data)



                return host_penalty_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CancelReservationResponse200HostPenaltyType0 | None | Unset, data)

        host_penalty = _parse_host_penalty(d.pop("hostPenalty", UNSET))


        note = d.pop("note", UNSET)

        _channel_booking = d.pop("channelBooking", UNSET)
        channel_booking: CancelReservationResponse200ChannelBooking | Unset
        if isinstance(_channel_booking,  Unset):
            channel_booking = UNSET
        else:
            channel_booking = CancelReservationResponse200ChannelBooking.from_dict(_channel_booking)




        _pms = d.pop("pms", UNSET)
        pms: ReservationPmsOutcome | Unset
        if isinstance(_pms,  Unset):
            pms = UNSET
        else:
            pms = ReservationPmsOutcome.from_dict(_pms)




        cancel_reservation_response_200 = cls(
            id=id,
            confirmation_code=confirmation_code,
            listing_id=listing_id,
            status=status,
            channel_cancelled=channel_cancelled,
            check_in=check_in,
            check_out=check_out,
            updated_at=updated_at,
            already_cancelled=already_cancelled,
            cancelled_in=cancelled_in,
            reason_code=reason_code,
            channel_status=channel_status,
            dry_run=dry_run,
            would_cancel_in=would_cancel_in,
            refusal=refusal,
            channel=channel,
            cancellation_policy=cancellation_policy,
            payout_at_stake=payout_at_stake,
            host_penalty=host_penalty,
            note=note,
            channel_booking=channel_booking,
            pms=pms,
        )


        cancel_reservation_response_200.additional_properties = d
        return cancel_reservation_response_200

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
