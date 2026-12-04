from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from dateutil.parser import isoparse
from typing import cast
import datetime






T = TypeVar("T", bound="SpendCap")



@_attrs_define
class SpendCap:
    """ Your monthly cap on API spend beyond the plan's included requests (billed from credits at $1 per 1,000). Once
    `spentUsd` reaches `monthlyCapUsd`, requests past the quota get `402 spend_cap_reached` until the cap is raised or
    removed, or the month resets at `resetsAt`. Usage, billing, Connect and webhook deliveries are never blocked. Set it
    with `PUT /v1/usage/spend-cap` or in Dashboard → Billing. The account owner is emailed at 80% and 100% of the cap.
    The cap covers the account and all its sub-workspaces.

        Attributes:
            monthly_cap_usd (float | None): The cap in USD; null = no cap. Example: 50.
            spent_usd (float): Spent this month (UTC) on requests beyond the plan's quota, in USD. Example: 12.4.
            remaining_usd (float | None): Cap minus spend, never below 0; null without a cap. Example: 37.6.
            reached (bool): Requests past the quota are being refused with `402 spend_cap_reached`.
            resets_at (datetime.datetime): When the month, and the spend, reset. Example: 2027-01-01T00:00:00.000Z.
     """

    monthly_cap_usd: float | None
    spent_usd: float
    remaining_usd: float | None
    reached: bool
    resets_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        monthly_cap_usd: float | None
        monthly_cap_usd = self.monthly_cap_usd

        spent_usd = self.spent_usd

        remaining_usd: float | None
        remaining_usd = self.remaining_usd

        reached = self.reached

        resets_at = self.resets_at.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "monthlyCapUsd": monthly_cap_usd,
            "spentUsd": spent_usd,
            "remainingUsd": remaining_usd,
            "reached": reached,
            "resetsAt": resets_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_monthly_cap_usd(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        monthly_cap_usd = _parse_monthly_cap_usd(d.pop("monthlyCapUsd"))


        spent_usd = d.pop("spentUsd")

        def _parse_remaining_usd(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        remaining_usd = _parse_remaining_usd(d.pop("remainingUsd"))


        reached = d.pop("reached")

        resets_at = isoparse(d.pop("resetsAt"))




        spend_cap = cls(
            monthly_cap_usd=monthly_cap_usd,
            spent_usd=spent_usd,
            remaining_usd=remaining_usd,
            reached=reached,
            resets_at=resets_at,
        )


        spend_cap.additional_properties = d
        return spend_cap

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
