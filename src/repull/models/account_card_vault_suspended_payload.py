from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.account_card_vault_suspended_payload_reason import AccountCardVaultSuspendedPayloadReason
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="AccountCardVaultSuspendedPayload")



@_attrs_define
class AccountCardVaultSuspendedPayload:
    """ Payload for the account.card_vault.suspended event.

        Attributes:
            reason (AccountCardVaultSuspendedPayloadReason):
            pay_url (None | str | Unset): Where to pay the unpaid invoice.
            docs_url (str | Unset):
     """

    reason: AccountCardVaultSuspendedPayloadReason
    pay_url: None | str | Unset = UNSET
    docs_url: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        reason = self.reason.value

        pay_url: None | str | Unset
        if isinstance(self.pay_url, Unset):
            pay_url = UNSET
        else:
            pay_url = self.pay_url

        docs_url = self.docs_url


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "reason": reason,
        })
        if pay_url is not UNSET:
            field_dict["payUrl"] = pay_url
        if docs_url is not UNSET:
            field_dict["docsUrl"] = docs_url

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        reason = AccountCardVaultSuspendedPayloadReason(d.pop("reason"))




        def _parse_pay_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pay_url = _parse_pay_url(d.pop("payUrl", UNSET))


        docs_url = d.pop("docsUrl", UNSET)

        account_card_vault_suspended_payload = cls(
            reason=reason,
            pay_url=pay_url,
            docs_url=docs_url,
        )


        account_card_vault_suspended_payload.additional_properties = d
        return account_card_vault_suspended_payload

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
