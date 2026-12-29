from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.cancel_reservation_body_reason_code import CancelReservationBodyReasonCode
from ..models.cancel_reservation_body_scope import CancelReservationBodyScope
from ..types import UNSET, Unset






T = TypeVar("T", bound="CancelReservationBody")



@_attrs_define
class CancelReservationBody:
    """ 
        Attributes:
            reason (str | Unset): Why it was cancelled; recorded on the reservation (and in the PMS's notes).
            scope (CancelReservationBodyScope | Unset): `repull`: cancel a channel booking (any channel connected directly:
                Airbnb, Booking.com, Vrbo, tiket.com and every other channel) in Repull only, while the channel processes the
                guest's cancellation. Its nights reopen on your other channels; the booking stays on its channel until the
                channel cancels it. Leave it out to cancel where the booking lives (a channel booking is then refused with `409
                reservation_owned_by_channel`). Not with `reasonCode`.
            reason_code (CancelReservationBodyReasonCode | Unset): Airbnb only: cancel this confirmed Airbnb booking **on
                Airbnb, as the host**, with Airbnb’s own reason. Airbnb’s host cancellation penalties apply — preview with
                `dryRun` first. Without it an Airbnb booking is refused with `409 reservation_owned_by_channel`, as before.
                Other channels: `422 channel_not_supported`. On a PMS or direct booking it is recorded as the reason.
            dry_run (bool | Unset): `true`: change nothing anywhere and answer what would happen — where it would be
                cancelled (or the refusal it would get), the policy and the payout at stake. `hostPenalty` is always `null`
                (Airbnb does not preview the host penalty).
     """

    reason: str | Unset = UNSET
    scope: CancelReservationBodyScope | Unset = UNSET
    reason_code: CancelReservationBodyReasonCode | Unset = UNSET
    dry_run: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        reason = self.reason

        scope: str | Unset = UNSET
        if not isinstance(self.scope, Unset):
            scope = self.scope.value


        reason_code: str | Unset = UNSET
        if not isinstance(self.reason_code, Unset):
            reason_code = self.reason_code.value


        dry_run = self.dry_run


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if reason is not UNSET:
            field_dict["reason"] = reason
        if scope is not UNSET:
            field_dict["scope"] = scope
        if reason_code is not UNSET:
            field_dict["reasonCode"] = reason_code
        if dry_run is not UNSET:
            field_dict["dryRun"] = dry_run

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        reason = d.pop("reason", UNSET)

        _scope = d.pop("scope", UNSET)
        scope: CancelReservationBodyScope | Unset
        if isinstance(_scope,  Unset):
            scope = UNSET
        else:
            scope = CancelReservationBodyScope(_scope)




        _reason_code = d.pop("reasonCode", UNSET)
        reason_code: CancelReservationBodyReasonCode | Unset
        if isinstance(_reason_code,  Unset):
            reason_code = UNSET
        else:
            reason_code = CancelReservationBodyReasonCode(_reason_code)




        dry_run = d.pop("dryRun", UNSET)

        cancel_reservation_body = cls(
            reason=reason,
            scope=scope,
            reason_code=reason_code,
            dry_run=dry_run,
        )


        cancel_reservation_body.additional_properties = d
        return cancel_reservation_body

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
