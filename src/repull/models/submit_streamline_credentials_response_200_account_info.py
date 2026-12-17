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






T = TypeVar("T", bound="SubmitStreamlineCredentialsResponse200AccountInfo")



@_attrs_define
class SubmitStreamlineCredentialsResponse200AccountInfo:
    """ 
        Attributes:
            advertiser_id (str | Unset): The property manager's advertiser id in Repull's Streamline partner feed. Example:
                3b3ghi.
            account_name (None | str | Unset): The property manager's company name.
            token_expires_on (datetime.date | None | Unset): The date the token pair expires. Repull renews it before then.
                Null when Streamline did not say.
     """

    advertiser_id: str | Unset = UNSET
    account_name: None | str | Unset = UNSET
    token_expires_on: datetime.date | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        advertiser_id = self.advertiser_id

        account_name: None | str | Unset
        if isinstance(self.account_name, Unset):
            account_name = UNSET
        else:
            account_name = self.account_name

        token_expires_on: None | str | Unset
        if isinstance(self.token_expires_on, Unset):
            token_expires_on = UNSET
        elif isinstance(self.token_expires_on, datetime.date):
            token_expires_on = self.token_expires_on.isoformat()
        else:
            token_expires_on = self.token_expires_on


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if advertiser_id is not UNSET:
            field_dict["advertiserId"] = advertiser_id
        if account_name is not UNSET:
            field_dict["accountName"] = account_name
        if token_expires_on is not UNSET:
            field_dict["tokenExpiresOn"] = token_expires_on

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        advertiser_id = d.pop("advertiserId", UNSET)

        def _parse_account_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        account_name = _parse_account_name(d.pop("accountName", UNSET))


        def _parse_token_expires_on(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                token_expires_on_type_0 = isoparse(data).date()



                return token_expires_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        token_expires_on = _parse_token_expires_on(d.pop("tokenExpiresOn", UNSET))


        submit_streamline_credentials_response_200_account_info = cls(
            advertiser_id=advertiser_id,
            account_name=account_name,
            token_expires_on=token_expires_on,
        )


        submit_streamline_credentials_response_200_account_info.additional_properties = d
        return submit_streamline_credentials_response_200_account_info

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
