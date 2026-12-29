from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.report_guest_misconduct_booking_guest_misconduct_report_damage import ReportGuestMisconductBookingGuestMisconductReportDamage





T = TypeVar("T", bound="ReportGuestMisconductBookingGuestMisconductReport")



@_attrs_define
class ReportGuestMisconductBookingGuestMisconductReport:
    """ A Booking.com booking (official connection).

        Attributes:
            category_id (str): A category `id` from `GET /v1/reservations/guest-misconduct-categories`. Example: 3.
            details (str): What happened, in your words (Booking.com's limit: 240 characters). Example: Broke the coffee
                table and left the balcony door open during a storm..
            escalate (bool): `true`: ask Booking.com to follow the report up with you. `false`: only record it.
            allow_rebooking (bool): `false`: stop this guest booking your property again.
            subcategory_id (None | str | Unset): One of the category's `subcategories[].id`, when it has them. Example: 12.
            damage (ReportGuestMisconductBookingGuestMisconductReportDamage | Unset): For the property-damage category: the
                damage, as the category's `additionalFields` describe it.
     """

    category_id: str
    details: str
    escalate: bool
    allow_rebooking: bool
    subcategory_id: None | str | Unset = UNSET
    damage: ReportGuestMisconductBookingGuestMisconductReportDamage | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.report_guest_misconduct_booking_guest_misconduct_report_damage import ReportGuestMisconductBookingGuestMisconductReportDamage
        category_id = self.category_id

        details = self.details

        escalate = self.escalate

        allow_rebooking = self.allow_rebooking

        subcategory_id: None | str | Unset
        if isinstance(self.subcategory_id, Unset):
            subcategory_id = UNSET
        else:
            subcategory_id = self.subcategory_id

        damage: dict[str, Any] | Unset = UNSET
        if not isinstance(self.damage, Unset):
            damage = self.damage.to_dict()


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "categoryId": category_id,
            "details": details,
            "escalate": escalate,
            "allowRebooking": allow_rebooking,
        })
        if subcategory_id is not UNSET:
            field_dict["subcategoryId"] = subcategory_id
        if damage is not UNSET:
            field_dict["damage"] = damage

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.report_guest_misconduct_booking_guest_misconduct_report_damage import ReportGuestMisconductBookingGuestMisconductReportDamage
        d = dict(src_dict)
        category_id = d.pop("categoryId")

        details = d.pop("details")

        escalate = d.pop("escalate")

        allow_rebooking = d.pop("allowRebooking")

        def _parse_subcategory_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        subcategory_id = _parse_subcategory_id(d.pop("subcategoryId", UNSET))


        _damage = d.pop("damage", UNSET)
        damage: ReportGuestMisconductBookingGuestMisconductReportDamage | Unset
        if isinstance(_damage,  Unset):
            damage = UNSET
        else:
            damage = ReportGuestMisconductBookingGuestMisconductReportDamage.from_dict(_damage)




        report_guest_misconduct_booking_guest_misconduct_report = cls(
            category_id=category_id,
            details=details,
            escalate=escalate,
            allow_rebooking=allow_rebooking,
            subcategory_id=subcategory_id,
            damage=damage,
        )

        return report_guest_misconduct_booking_guest_misconduct_report

