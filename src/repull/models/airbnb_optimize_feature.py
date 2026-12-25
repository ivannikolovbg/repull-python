from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.airbnb_optimize_feature_state import AirbnbOptimizeFeatureState
from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
import datetime






T = TypeVar("T", bound="AirbnbOptimizeFeature")



@_attrs_define
class AirbnbOptimizeFeature:
    """ Whether Airbnb has switched Optimize for Airbnb on. Airbnb enables it per Airbnb account; until then there are no
    opportunities and opting in answers `409 optimize_not_enabled`.

        Attributes:
            state (AirbnbOptimizeFeatureState): `enabled`: Airbnb sends opportunities for this account. `not_enabled`:
                Airbnb has not switched it on yet (checked again daily). `unknown`: not checked yet.
            checked_at (datetime.datetime | None): When Repull last asked Airbnb.
            enabled_accounts (int | Unset): Workspace list only: connected Airbnb accounts Airbnb has enabled.
            not_enabled_accounts (int | Unset): Workspace list only: connected Airbnb accounts Airbnb has not enabled yet.
     """

    state: AirbnbOptimizeFeatureState
    checked_at: datetime.datetime | None
    enabled_accounts: int | Unset = UNSET
    not_enabled_accounts: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        state = self.state.value

        checked_at: None | str
        if isinstance(self.checked_at, datetime.datetime):
            checked_at = self.checked_at.isoformat()
        else:
            checked_at = self.checked_at

        enabled_accounts = self.enabled_accounts

        not_enabled_accounts = self.not_enabled_accounts


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "state": state,
            "checkedAt": checked_at,
        })
        if enabled_accounts is not UNSET:
            field_dict["enabledAccounts"] = enabled_accounts
        if not_enabled_accounts is not UNSET:
            field_dict["notEnabledAccounts"] = not_enabled_accounts

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        state = AirbnbOptimizeFeatureState(d.pop("state"))




        def _parse_checked_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                checked_at_type_0 = isoparse(data)



                return checked_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        checked_at = _parse_checked_at(d.pop("checkedAt"))


        enabled_accounts = d.pop("enabledAccounts", UNSET)

        not_enabled_accounts = d.pop("notEnabledAccounts", UNSET)

        airbnb_optimize_feature = cls(
            state=state,
            checked_at=checked_at,
            enabled_accounts=enabled_accounts,
            not_enabled_accounts=not_enabled_accounts,
        )


        airbnb_optimize_feature.additional_properties = d
        return airbnb_optimize_feature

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
