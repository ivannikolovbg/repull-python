from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.get_expedia_connection_response_200_data_accounts_item_code_required_channel import GetExpediaConnectionResponse200DataAccountsItemCodeRequiredChannel
from ..models.get_expedia_connection_response_200_data_accounts_item_code_required_kind import GetExpediaConnectionResponse200DataAccountsItemCodeRequiredKind
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="GetExpediaConnectionResponse200DataAccountsItemCodeRequired")



@_attrs_define
class GetExpediaConnectionResponse200DataAccountsItemCodeRequired:
    """ Set while Expedia waits for a code (`sign_in`: emailed on a new device; `mfa`: a step-up verification by text or
    email) — send it to `POST /v1/connect/expedia-login/code`.

        Attributes:
            kind (GetExpediaConnectionResponse200DataAccountsItemCodeRequiredKind | Unset):
            channel (GetExpediaConnectionResponse200DataAccountsItemCodeRequiredChannel | Unset):
            sent_to (None | str | Unset):
            prompt (None | str | Unset):
     """

    kind: GetExpediaConnectionResponse200DataAccountsItemCodeRequiredKind | Unset = UNSET
    channel: GetExpediaConnectionResponse200DataAccountsItemCodeRequiredChannel | Unset = UNSET
    sent_to: None | str | Unset = UNSET
    prompt: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind.value


        channel: str | Unset = UNSET
        if not isinstance(self.channel, Unset):
            channel = self.channel.value


        sent_to: None | str | Unset
        if isinstance(self.sent_to, Unset):
            sent_to = UNSET
        else:
            sent_to = self.sent_to

        prompt: None | str | Unset
        if isinstance(self.prompt, Unset):
            prompt = UNSET
        else:
            prompt = self.prompt


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if kind is not UNSET:
            field_dict["kind"] = kind
        if channel is not UNSET:
            field_dict["channel"] = channel
        if sent_to is not UNSET:
            field_dict["sentTo"] = sent_to
        if prompt is not UNSET:
            field_dict["prompt"] = prompt

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _kind = d.pop("kind", UNSET)
        kind: GetExpediaConnectionResponse200DataAccountsItemCodeRequiredKind | Unset
        if isinstance(_kind,  Unset):
            kind = UNSET
        else:
            kind = GetExpediaConnectionResponse200DataAccountsItemCodeRequiredKind(_kind)




        _channel = d.pop("channel", UNSET)
        channel: GetExpediaConnectionResponse200DataAccountsItemCodeRequiredChannel | Unset
        if isinstance(_channel,  Unset):
            channel = UNSET
        else:
            channel = GetExpediaConnectionResponse200DataAccountsItemCodeRequiredChannel(_channel)




        def _parse_sent_to(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sent_to = _parse_sent_to(d.pop("sentTo", UNSET))


        def _parse_prompt(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        prompt = _parse_prompt(d.pop("prompt", UNSET))


        get_expedia_connection_response_200_data_accounts_item_code_required = cls(
            kind=kind,
            channel=channel,
            sent_to=sent_to,
            prompt=prompt,
        )


        get_expedia_connection_response_200_data_accounts_item_code_required.additional_properties = d
        return get_expedia_connection_response_200_data_accounts_item_code_required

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
