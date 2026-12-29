from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="ReportInvalidCardBookingInvalidCardReport")



@_attrs_define
class ReportInvalidCardBookingInvalidCardReport:
    """ A Booking.com booking (official connection). `{}` or no body reports the card.

        Attributes:
            cancel (bool | Unset): `true`: cancel the booking because the card is invalid, instead of only reporting it.
                Default: False.
     """

    cancel: bool | Unset = False





    def to_dict(self) -> dict[str, Any]:
        cancel = self.cancel


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if cancel is not UNSET:
            field_dict["cancel"] = cancel

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        cancel = d.pop("cancel", UNSET)

        report_invalid_card_booking_invalid_card_report = cls(
            cancel=cancel,
        )

        return report_invalid_card_booking_invalid_card_report

