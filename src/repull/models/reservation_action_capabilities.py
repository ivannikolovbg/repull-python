from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.reservation_action_capabilities_windows import ReservationActionCapabilitiesWindows





T = TypeVar("T", bound="ReservationActionCapabilities")



@_attrs_define
class ReservationActionCapabilities:
    """ What the reservation actions can do on this reservation right now, so an app shows the right actions instead of
    learning from a `422` or `409`. Only on `GET /v1/reservations/{id}` (not on list rows or webhooks). The flags are
    booleans; for the actions a channel only takes inside a time window, `windows` carries that window under the same
    name, so an app can say when an action opens or closes. The channel still decides: a refusal comes back as `422
    channel_rejected` with its reason.

    Booking.com reports need the official Booking.com connection (not an Extranet login). Booking.com's windows, in the
    property's time zone: no-show from 00:00 on the check-in date until 48 hours after the check-out date; invalid card
    from the booking until 00:00 on the check-in date; stay change from 00:00 on the check-in date; guest misconduct
    from the check-in date until 7 days after the check-out date. Expedia: no-show from 00:00 on the check-in date.

        Example:
            {'canAccept': False, 'canDecline': False, 'canCancel': False, 'canReportNoShow': True, 'canReportInvalidCard':
                False, 'canChangeStay': True, 'canReportMisconduct': True, 'windows': {'canReportNoShow': {'from':
                '2026-12-19T23:00:00.000Z', 'until': '2026-12-24T23:00:00.000Z'}, 'canReportInvalidCard': {'from':
                '2026-11-01T10:00:00.000Z', 'until': '2026-12-19T23:00:00.000Z'}, 'canChangeStay': {'from':
                '2026-12-19T23:00:00.000Z', 'until': None}, 'canReportMisconduct': {'from': '2026-12-19T23:00:00.000Z', 'until':
                '2026-12-29T23:00:00.000Z'}}}

        Attributes:
            can_accept (bool): `POST /v1/reservations/{id}/accept` would accept it: a pending booking request
                (`pendingReason: host_approval`) that has not lapsed, on Airbnb, Vrbo, Booking.com (official connection) or a
                PMS that answers requests.
            can_decline (bool): `POST /v1/reservations/{id}/decline` would decline it (the same requests as `canAccept`).
            can_cancel (bool): `POST /v1/reservations/{id}/cancel` cancels it where it lives: a direct, website or owner
                booking, or one made in a PMS whose API cancels, that has not checked out. A channel booking reads `false` —
                cancel it on the channel, or in Repull only with `scope: "repull"`.
            can_report_no_show (bool): `POST /v1/reservations/{id}/no-show` would report a no-show now: a confirmed
                Booking.com (official connection) or Expedia booking inside `windows.canReportNoShow`, not already reported.
            can_report_invalid_card (bool): `POST /v1/reservations/{id}/invalid-card` would report the card invalid now: a
                confirmed Booking.com booking (official connection) inside `windows.canReportInvalidCard`, not already reported.
                Cancelling for the invalid card (`cancel: true`) is decided by Booking.com, usually after the guest did not give
                a new card.
            can_change_stay (bool): `PATCH /v1/reservations/{id}` with `checkOut` and/or `total` would change the stay on
                Booking.com now: a confirmed Booking.com booking (official connection) from its check-in date. Booking.com
                refuses it for properties on Booking.com payments, which Repull cannot see — that refusal comes back as `422
                channel_rejected`.
            can_report_misconduct (bool): `POST /v1/reservations/{id}/guest-misconduct` would report misconduct now: a
                Booking.com booking (official connection) inside `windows.canReportMisconduct`, not already reported.
            windows (ReservationActionCapabilitiesWindows): The channel's window for each window-bound action, under the
                flag's name.
     """

    can_accept: bool
    can_decline: bool
    can_cancel: bool
    can_report_no_show: bool
    can_report_invalid_card: bool
    can_change_stay: bool
    can_report_misconduct: bool
    windows: ReservationActionCapabilitiesWindows
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.reservation_action_capabilities_windows import ReservationActionCapabilitiesWindows
        can_accept = self.can_accept

        can_decline = self.can_decline

        can_cancel = self.can_cancel

        can_report_no_show = self.can_report_no_show

        can_report_invalid_card = self.can_report_invalid_card

        can_change_stay = self.can_change_stay

        can_report_misconduct = self.can_report_misconduct

        windows = self.windows.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "canAccept": can_accept,
            "canDecline": can_decline,
            "canCancel": can_cancel,
            "canReportNoShow": can_report_no_show,
            "canReportInvalidCard": can_report_invalid_card,
            "canChangeStay": can_change_stay,
            "canReportMisconduct": can_report_misconduct,
            "windows": windows,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.reservation_action_capabilities_windows import ReservationActionCapabilitiesWindows
        d = dict(src_dict)
        can_accept = d.pop("canAccept")

        can_decline = d.pop("canDecline")

        can_cancel = d.pop("canCancel")

        can_report_no_show = d.pop("canReportNoShow")

        can_report_invalid_card = d.pop("canReportInvalidCard")

        can_change_stay = d.pop("canChangeStay")

        can_report_misconduct = d.pop("canReportMisconduct")

        windows = ReservationActionCapabilitiesWindows.from_dict(d.pop("windows"))




        reservation_action_capabilities = cls(
            can_accept=can_accept,
            can_decline=can_decline,
            can_cancel=can_cancel,
            can_report_no_show=can_report_no_show,
            can_report_invalid_card=can_report_invalid_card,
            can_change_stay=can_change_stay,
            can_report_misconduct=can_report_misconduct,
            windows=windows,
        )


        reservation_action_capabilities.additional_properties = d
        return reservation_action_capabilities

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
