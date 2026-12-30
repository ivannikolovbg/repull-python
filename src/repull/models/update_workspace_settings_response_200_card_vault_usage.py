from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
import datetime






T = TypeVar("T", bound="UpdateWorkspaceSettingsResponse200CardVaultUsage")



@_attrs_define
class UpdateWorkspaceSettingsResponse200CardVaultUsage:
    """ While on: this month (UTC) and all time.

        Attributes:
            period_start (datetime.datetime | Unset):
            tokenized_this_period (int | Unset):
            tokenized_all_time (int | Unset):
            reveals_last_30_days (int | Unset):
            last_reveal_at (datetime.datetime | None | Unset):
            cost_this_period_usd (float | Unset):
     """

    period_start: datetime.datetime | Unset = UNSET
    tokenized_this_period: int | Unset = UNSET
    tokenized_all_time: int | Unset = UNSET
    reveals_last_30_days: int | Unset = UNSET
    last_reveal_at: datetime.datetime | None | Unset = UNSET
    cost_this_period_usd: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        period_start: str | Unset = UNSET
        if not isinstance(self.period_start, Unset):
            period_start = self.period_start.isoformat()

        tokenized_this_period = self.tokenized_this_period

        tokenized_all_time = self.tokenized_all_time

        reveals_last_30_days = self.reveals_last_30_days

        last_reveal_at: None | str | Unset
        if isinstance(self.last_reveal_at, Unset):
            last_reveal_at = UNSET
        elif isinstance(self.last_reveal_at, datetime.datetime):
            last_reveal_at = self.last_reveal_at.isoformat()
        else:
            last_reveal_at = self.last_reveal_at

        cost_this_period_usd = self.cost_this_period_usd


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if period_start is not UNSET:
            field_dict["periodStart"] = period_start
        if tokenized_this_period is not UNSET:
            field_dict["tokenizedThisPeriod"] = tokenized_this_period
        if tokenized_all_time is not UNSET:
            field_dict["tokenizedAllTime"] = tokenized_all_time
        if reveals_last_30_days is not UNSET:
            field_dict["revealsLast30Days"] = reveals_last_30_days
        if last_reveal_at is not UNSET:
            field_dict["lastRevealAt"] = last_reveal_at
        if cost_this_period_usd is not UNSET:
            field_dict["costThisPeriodUsd"] = cost_this_period_usd

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _period_start = d.pop("periodStart", UNSET)
        period_start: datetime.datetime | Unset
        if isinstance(_period_start,  Unset):
            period_start = UNSET
        else:
            period_start = isoparse(_period_start)




        tokenized_this_period = d.pop("tokenizedThisPeriod", UNSET)

        tokenized_all_time = d.pop("tokenizedAllTime", UNSET)

        reveals_last_30_days = d.pop("revealsLast30Days", UNSET)

        def _parse_last_reveal_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_reveal_at_type_0 = isoparse(data)



                return last_reveal_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_reveal_at = _parse_last_reveal_at(d.pop("lastRevealAt", UNSET))


        cost_this_period_usd = d.pop("costThisPeriodUsd", UNSET)

        update_workspace_settings_response_200_card_vault_usage = cls(
            period_start=period_start,
            tokenized_this_period=tokenized_this_period,
            tokenized_all_time=tokenized_all_time,
            reveals_last_30_days=reveals_last_30_days,
            last_reveal_at=last_reveal_at,
            cost_this_period_usd=cost_this_period_usd,
        )


        update_workspace_settings_response_200_card_vault_usage.additional_properties = d
        return update_workspace_settings_response_200_card_vault_usage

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
