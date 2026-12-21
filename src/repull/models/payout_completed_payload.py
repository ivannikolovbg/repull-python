from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.payout_completed_payload_channel import PayoutCompletedPayloadChannel
from ..models.payout_completed_payload_platform import PayoutCompletedPayloadPlatform
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.airbnb_transaction import AirbnbTransaction
  from ..models.transaction import Transaction
  from ..models.vrbo_transaction import VrboTransaction





T = TypeVar("T", bound="PayoutCompletedPayload")



@_attrs_define
class PayoutCompletedPayload:
    """ Payload for `payout.completed`: one payout a channel made to the host and every line it paid. Sent for Airbnb, Vrbo
    and Booking.com (Payments by Booking.com) payouts; `platform` says which. `lines` are exactly that channel's ledger
    rows for the payout — `AirbnbTransaction` (`GET /v1/channels/airbnb/transactions?payout_id=`), `VrboTransaction`
    (`GET /v1/channels/vrbo/transactions?payout_id=`) or `Transaction` (`GET /v1/channels/booking/transactions`, rows
    with that `payout.payoutId`) — ids included, so you can deduplicate on `transactionId` across webhooks and reads.
    `payout` is the payout's own row (Airbnb, Vrbo) or, for Booking.com, the bank transfer summed over the bookings sent
    (`transactionId` = `payout.payoutId`). The lines' signed `amount`s sum to `payout.payout.paidOutAmount`. Payouts
    stored before Vrbo and Booking.com events existed (2026-12-21) are never sent.

        Attributes:
            channel (PayoutCompletedPayloadChannel): Same as `platform`.
            platform (PayoutCompletedPayloadPlatform): The channel that paid, as `GET /v1/transactions` names it (`booking`
                = Booking.com, however it is connected). Additive (2026-12-21): Airbnb events carry it too.
            account_id (None | str): The account that was paid: the Airbnb host id; the Vrbo account (`vrbo:…`, as `GET
                /v1/channels/vrbo/connection` names it); the Booking.com property (hotel) id, `null` when unknown. Example:
                10000001.
            payout (AirbnbTransaction | Transaction | VrboTransaction): `AirbnbTransaction` when `platform` is `airbnb`,
                `VrboTransaction` for `vrbo`, `Transaction` for `booking`.
            lines (list[AirbnbTransaction | Transaction | VrboTransaction]): In payout order (`payout.lineIndex`) for Airbnb
                and Vrbo. Same type as `payout`.
            account_name (None | str | Unset):
     """

    channel: PayoutCompletedPayloadChannel
    platform: PayoutCompletedPayloadPlatform
    account_id: None | str
    payout: AirbnbTransaction | Transaction | VrboTransaction
    lines: list[AirbnbTransaction | Transaction | VrboTransaction]
    account_name: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.airbnb_transaction import AirbnbTransaction
        from ..models.transaction import Transaction
        from ..models.vrbo_transaction import VrboTransaction
        channel = self.channel.value

        platform = self.platform.value

        account_id: None | str
        account_id = self.account_id

        payout: dict[str, Any]
        if isinstance(self.payout, AirbnbTransaction):
            payout = self.payout.to_dict()
        elif isinstance(self.payout, VrboTransaction):
            payout = self.payout.to_dict()
        else:
            payout = self.payout.to_dict()


        lines = []
        for lines_item_data in self.lines:
            lines_item: dict[str, Any]
            if isinstance(lines_item_data, AirbnbTransaction):
                lines_item = lines_item_data.to_dict()
            elif isinstance(lines_item_data, VrboTransaction):
                lines_item = lines_item_data.to_dict()
            else:
                lines_item = lines_item_data.to_dict()

            lines.append(lines_item)



        account_name: None | str | Unset
        if isinstance(self.account_name, Unset):
            account_name = UNSET
        else:
            account_name = self.account_name


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "channel": channel,
            "platform": platform,
            "accountId": account_id,
            "payout": payout,
            "lines": lines,
        })
        if account_name is not UNSET:
            field_dict["accountName"] = account_name

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.airbnb_transaction import AirbnbTransaction
        from ..models.transaction import Transaction
        from ..models.vrbo_transaction import VrboTransaction
        d = dict(src_dict)
        channel = PayoutCompletedPayloadChannel(d.pop("channel"))




        platform = PayoutCompletedPayloadPlatform(d.pop("platform"))




        def _parse_account_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        account_id = _parse_account_id(d.pop("accountId"))


        def _parse_payout(data: object) -> AirbnbTransaction | Transaction | VrboTransaction:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                payout_type_0 = AirbnbTransaction.from_dict(data)



                return payout_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                payout_type_1 = VrboTransaction.from_dict(data)



                return payout_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            payout_type_2 = Transaction.from_dict(data)



            return payout_type_2

        payout = _parse_payout(d.pop("payout"))


        lines = []
        _lines = d.pop("lines")
        for lines_item_data in (_lines):
            def _parse_lines_item(data: object) -> AirbnbTransaction | Transaction | VrboTransaction:
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    lines_item_type_0 = AirbnbTransaction.from_dict(data)



                    return lines_item_type_0
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    lines_item_type_1 = VrboTransaction.from_dict(data)



                    return lines_item_type_1
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                if not isinstance(data, dict):
                    raise TypeError()
                lines_item_type_2 = Transaction.from_dict(data)



                return lines_item_type_2

            lines_item = _parse_lines_item(lines_item_data)

            lines.append(lines_item)


        def _parse_account_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        account_name = _parse_account_name(d.pop("accountName", UNSET))


        payout_completed_payload = cls(
            channel=channel,
            platform=platform,
            account_id=account_id,
            payout=payout,
            lines=lines,
            account_name=account_name,
        )


        payout_completed_payload.additional_properties = d
        return payout_completed_payload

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
