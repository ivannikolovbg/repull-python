from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.report_guest_misconduct_expedia_guest_misconduct_report_category_id import ReportGuestMisconductExpediaGuestMisconductReportCategoryId






T = TypeVar("T", bound="ReportGuestMisconductExpediaGuestMisconductReport")



@_attrs_define
class ReportGuestMisconductExpediaGuestMisconductReport:
    """ An Expedia booking. Booking.com's `subcategoryId`, `escalate`, `allowRebooking` and `damage` are refused.

        Attributes:
            category_id (ReportGuestMisconductExpediaGuestMisconductReportCategoryId): One of `GET /v1/reservations/guest-
                misconduct-categories?channel=expedia`. Example: damaged_property.
            details (str): What happened, in your words (Expedia's limit: 1000 characters). Example: Broke the coffee table
                and the balcony door..
     """

    category_id: ReportGuestMisconductExpediaGuestMisconductReportCategoryId
    details: str





    def to_dict(self) -> dict[str, Any]:
        category_id = self.category_id.value

        details = self.details


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "categoryId": category_id,
            "details": details,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        category_id = ReportGuestMisconductExpediaGuestMisconductReportCategoryId(d.pop("categoryId"))




        details = d.pop("details")

        report_guest_misconduct_expedia_guest_misconduct_report = cls(
            category_id=category_id,
            details=details,
        )

        return report_guest_misconduct_expedia_guest_misconduct_report

