from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.start_expedia_login_response_201_status import StartExpediaLoginResponse201Status
from ..types import UNSET, Unset






T = TypeVar("T", bound="StartExpediaLoginResponse201")



@_attrs_define
class StartExpediaLoginResponse201:
    """ 
        Attributes:
            account_id (int | Unset):
            status (StartExpediaLoginResponse201Status | Unset):
     """

    account_id: int | Unset = UNSET
    status: StartExpediaLoginResponse201Status | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        account_id = self.account_id

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value



        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if account_id is not UNSET:
            field_dict["accountId"] = account_id
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        account_id = d.pop("accountId", UNSET)

        _status = d.pop("status", UNSET)
        status: StartExpediaLoginResponse201Status | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = StartExpediaLoginResponse201Status(_status)




        start_expedia_login_response_201 = cls(
            account_id=account_id,
            status=status,
        )


        start_expedia_login_response_201.additional_properties = d
        return start_expedia_login_response_201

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
