from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.refresh_transactions_body_platform import RefreshTransactionsBodyPlatform
from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
import datetime






T = TypeVar("T", bound="RefreshTransactionsBody")



@_attrs_define
class RefreshTransactionsBody:
    """ 
        Attributes:
            platform (RefreshTransactionsBodyPlatform | Unset): Only this channel. Omit for every connected channel.
            account (str | Unset): Only this account, `provider:externalAccountId` (as `account` on a transaction). Example:
                airbnb:10000001.
            account_id (str | Unset): The same as `account`; a bare id needs `platform`. Example: 10000001.
            start_date (datetime.date | Unset): Inclusive lower bound of what is read (YYYY-MM-DD).
            end_date (datetime.date | Unset): Inclusive upper bound (YYYY-MM-DD).
     """

    platform: RefreshTransactionsBodyPlatform | Unset = UNSET
    account: str | Unset = UNSET
    account_id: str | Unset = UNSET
    start_date: datetime.date | Unset = UNSET
    end_date: datetime.date | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        platform: str | Unset = UNSET
        if not isinstance(self.platform, Unset):
            platform = self.platform.value


        account = self.account

        account_id = self.account_id

        start_date: str | Unset = UNSET
        if not isinstance(self.start_date, Unset):
            start_date = self.start_date.isoformat()

        end_date: str | Unset = UNSET
        if not isinstance(self.end_date, Unset):
            end_date = self.end_date.isoformat()


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if platform is not UNSET:
            field_dict["platform"] = platform
        if account is not UNSET:
            field_dict["account"] = account
        if account_id is not UNSET:
            field_dict["account_id"] = account_id
        if start_date is not UNSET:
            field_dict["start_date"] = start_date
        if end_date is not UNSET:
            field_dict["end_date"] = end_date

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _platform = d.pop("platform", UNSET)
        platform: RefreshTransactionsBodyPlatform | Unset
        if isinstance(_platform,  Unset):
            platform = UNSET
        else:
            platform = RefreshTransactionsBodyPlatform(_platform)




        account = d.pop("account", UNSET)

        account_id = d.pop("account_id", UNSET)

        _start_date = d.pop("start_date", UNSET)
        start_date: datetime.date | Unset
        if isinstance(_start_date,  Unset):
            start_date = UNSET
        else:
            start_date = isoparse(_start_date).date()




        _end_date = d.pop("end_date", UNSET)
        end_date: datetime.date | Unset
        if isinstance(_end_date,  Unset):
            end_date = UNSET
        else:
            end_date = isoparse(_end_date).date()




        refresh_transactions_body = cls(
            platform=platform,
            account=account,
            account_id=account_id,
            start_date=start_date,
            end_date=end_date,
        )

        return refresh_transactions_body

