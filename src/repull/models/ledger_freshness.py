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

if TYPE_CHECKING:
  from ..models.ledger_freshness_accounts_item import LedgerFreshnessAccountsItem





T = TypeVar("T", bound="LedgerFreshness")



@_attrs_define
class LedgerFreshness:
    """ When each connected account's transactions were last read from its channel. `stale` is `true` only when every
    account is; `reason` is `partial_account_staleness` when some are — read `accounts[]`.

        Attributes:
            last_synced_at (datetime.datetime | None | Unset):
            stale (bool | Unset):
            reason (str | Unset): `ok`, `partial_account_staleness`, `no_accounts`, `importing` (an account is still being
                imported; see `importNotice`), or the reason of the stale accounts (`never_synced`, `refreshing`,
                `reconnect_required`, `sync_lag_>_24h`, …).
            accounts (list[LedgerFreshnessAccountsItem] | Unset):
     """

    last_synced_at: datetime.datetime | None | Unset = UNSET
    stale: bool | Unset = UNSET
    reason: str | Unset = UNSET
    accounts: list[LedgerFreshnessAccountsItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.ledger_freshness_accounts_item import LedgerFreshnessAccountsItem
        last_synced_at: None | str | Unset
        if isinstance(self.last_synced_at, Unset):
            last_synced_at = UNSET
        elif isinstance(self.last_synced_at, datetime.datetime):
            last_synced_at = self.last_synced_at.isoformat()
        else:
            last_synced_at = self.last_synced_at

        stale = self.stale

        reason = self.reason

        accounts: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.accounts, Unset):
            accounts = []
            for accounts_item_data in self.accounts:
                accounts_item = accounts_item_data.to_dict()
                accounts.append(accounts_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if last_synced_at is not UNSET:
            field_dict["lastSyncedAt"] = last_synced_at
        if stale is not UNSET:
            field_dict["stale"] = stale
        if reason is not UNSET:
            field_dict["reason"] = reason
        if accounts is not UNSET:
            field_dict["accounts"] = accounts

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ledger_freshness_accounts_item import LedgerFreshnessAccountsItem
        d = dict(src_dict)
        def _parse_last_synced_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_synced_at_type_0 = isoparse(data)



                return last_synced_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_synced_at = _parse_last_synced_at(d.pop("lastSyncedAt", UNSET))


        stale = d.pop("stale", UNSET)

        reason = d.pop("reason", UNSET)

        _accounts = d.pop("accounts", UNSET)
        accounts: list[LedgerFreshnessAccountsItem] | Unset = UNSET
        if _accounts is not UNSET:
            accounts = []
            for accounts_item_data in _accounts:
                accounts_item = LedgerFreshnessAccountsItem.from_dict(accounts_item_data)



                accounts.append(accounts_item)


        ledger_freshness = cls(
            last_synced_at=last_synced_at,
            stale=stale,
            reason=reason,
            accounts=accounts,
        )


        ledger_freshness.additional_properties = d
        return ledger_freshness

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
