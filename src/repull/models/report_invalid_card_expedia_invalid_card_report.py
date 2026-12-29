from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.report_invalid_card_expedia_invalid_card_report_reason import ReportInvalidCardExpediaInvalidCardReportReason
from ..types import UNSET, Unset






T = TypeVar("T", bound="ReportInvalidCardExpediaInvalidCardReport")



@_attrs_define
class ReportInvalidCardExpediaInvalidCardReport:
    """ An Expedia booking: Expedia asks the guest for a new card. `cancel` is refused.

        Attributes:
            reason (ReportInvalidCardExpediaInvalidCardReportReason): Why the card is invalid (Partner Central's reasons).
                Example: insufficient_funds.
            message (str | Unset): Optional: a note Expedia passes to the guest with the request for a new card.
     """

    reason: ReportInvalidCardExpediaInvalidCardReportReason
    message: str | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        reason = self.reason.value

        message = self.message


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "reason": reason,
        })
        if message is not UNSET:
            field_dict["message"] = message

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        reason = ReportInvalidCardExpediaInvalidCardReportReason(d.pop("reason"))




        message = d.pop("message", UNSET)

        report_invalid_card_expedia_invalid_card_report = cls(
            reason=reason,
            message=message,
        )

        return report_invalid_card_expedia_invalid_card_report

