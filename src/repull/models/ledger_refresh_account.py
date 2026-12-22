from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.ledger_refresh_account_platform import LedgerRefreshAccountPlatform
from ..models.ledger_refresh_account_status import LedgerRefreshAccountStatus
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.ledger_refresh_account_error import LedgerRefreshAccountError





T = TypeVar("T", bound="LedgerRefreshAccount")



@_attrs_define
class LedgerRefreshAccount:
    """ 
        Attributes:
            platform (LedgerRefreshAccountPlatform):
            status (LedgerRefreshAccountStatus):
            account_id (None | str | Unset): Airbnb host id, `vrbo:…` / `booking_extranet:…` handle, or Expedia property id.
            account_name (None | str | Unset):
            reason (str | Unset): Why it was skipped: `updated_by_booking`, `reconnect_required`, `listing_inactive`,
                `no_mapped_hotels`, `time_budget`.
            count (int | Unset): Lines written (refreshed accounts).
            job_id (str | Unset): The background read (queued accounts, when the channel gives one).
            error (LedgerRefreshAccountError | Unset):
     """

    platform: LedgerRefreshAccountPlatform
    status: LedgerRefreshAccountStatus
    account_id: None | str | Unset = UNSET
    account_name: None | str | Unset = UNSET
    reason: str | Unset = UNSET
    count: int | Unset = UNSET
    job_id: str | Unset = UNSET
    error: LedgerRefreshAccountError | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.ledger_refresh_account_error import LedgerRefreshAccountError
        platform = self.platform.value

        status = self.status.value

        account_id: None | str | Unset
        if isinstance(self.account_id, Unset):
            account_id = UNSET
        else:
            account_id = self.account_id

        account_name: None | str | Unset
        if isinstance(self.account_name, Unset):
            account_name = UNSET
        else:
            account_name = self.account_name

        reason = self.reason

        count = self.count

        job_id = self.job_id

        error: dict[str, Any] | Unset = UNSET
        if not isinstance(self.error, Unset):
            error = self.error.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "platform": platform,
            "status": status,
        })
        if account_id is not UNSET:
            field_dict["accountId"] = account_id
        if account_name is not UNSET:
            field_dict["accountName"] = account_name
        if reason is not UNSET:
            field_dict["reason"] = reason
        if count is not UNSET:
            field_dict["count"] = count
        if job_id is not UNSET:
            field_dict["jobId"] = job_id
        if error is not UNSET:
            field_dict["error"] = error

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ledger_refresh_account_error import LedgerRefreshAccountError
        d = dict(src_dict)
        platform = LedgerRefreshAccountPlatform(d.pop("platform"))




        status = LedgerRefreshAccountStatus(d.pop("status"))




        def _parse_account_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        account_id = _parse_account_id(d.pop("accountId", UNSET))


        def _parse_account_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        account_name = _parse_account_name(d.pop("accountName", UNSET))


        reason = d.pop("reason", UNSET)

        count = d.pop("count", UNSET)

        job_id = d.pop("jobId", UNSET)

        _error = d.pop("error", UNSET)
        error: LedgerRefreshAccountError | Unset
        if isinstance(_error,  Unset):
            error = UNSET
        else:
            error = LedgerRefreshAccountError.from_dict(_error)




        ledger_refresh_account = cls(
            platform=platform,
            status=status,
            account_id=account_id,
            account_name=account_name,
            reason=reason,
            count=count,
            job_id=job_id,
            error=error,
        )


        ledger_refresh_account.additional_properties = d
        return ledger_refresh_account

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
