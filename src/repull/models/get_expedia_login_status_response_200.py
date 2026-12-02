from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.get_expedia_login_status_response_200_code_channel import GetExpediaLoginStatusResponse200CodeChannel
from ..models.get_expedia_login_status_response_200_code_kind import GetExpediaLoginStatusResponse200CodeKind
from ..models.get_expedia_login_status_response_200_status import GetExpediaLoginStatusResponse200Status
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="GetExpediaLoginStatusResponse200")



@_attrs_define
class GetExpediaLoginStatusResponse200:
    """ 
        Attributes:
            account_id (int | Unset):
            status (GetExpediaLoginStatusResponse200Status | Unset):
            email (None | str | Unset):
            error_message (None | str | Unset):
            needs_code (bool | Unset):
            code_kind (GetExpediaLoginStatusResponse200CodeKind | Unset): `sign_in`: the code Expedia emails on a new
                device. `mfa`: a step-up verification code.
            code_sent_to (None | str | Unset): Where the code went, as Expedia shows it (e.g. `+1 ***-***-5350`,
                `i****a@repull.dev`).
            code_channel (GetExpediaLoginStatusResponse200CodeChannel | Unset):
            code_prompt (None | str | Unset): Expedia's own words for the step-up, to show the host.
            completed (bool | Unset): Signed in, and the session was opened with `mapping: api`: Connect is done.
            awaiting_mapping (bool | Unset):
     """

    account_id: int | Unset = UNSET
    status: GetExpediaLoginStatusResponse200Status | Unset = UNSET
    email: None | str | Unset = UNSET
    error_message: None | str | Unset = UNSET
    needs_code: bool | Unset = UNSET
    code_kind: GetExpediaLoginStatusResponse200CodeKind | Unset = UNSET
    code_sent_to: None | str | Unset = UNSET
    code_channel: GetExpediaLoginStatusResponse200CodeChannel | Unset = UNSET
    code_prompt: None | str | Unset = UNSET
    completed: bool | Unset = UNSET
    awaiting_mapping: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        account_id = self.account_id

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value


        email: None | str | Unset
        if isinstance(self.email, Unset):
            email = UNSET
        else:
            email = self.email

        error_message: None | str | Unset
        if isinstance(self.error_message, Unset):
            error_message = UNSET
        else:
            error_message = self.error_message

        needs_code = self.needs_code

        code_kind: str | Unset = UNSET
        if not isinstance(self.code_kind, Unset):
            code_kind = self.code_kind.value


        code_sent_to: None | str | Unset
        if isinstance(self.code_sent_to, Unset):
            code_sent_to = UNSET
        else:
            code_sent_to = self.code_sent_to

        code_channel: str | Unset = UNSET
        if not isinstance(self.code_channel, Unset):
            code_channel = self.code_channel.value


        code_prompt: None | str | Unset
        if isinstance(self.code_prompt, Unset):
            code_prompt = UNSET
        else:
            code_prompt = self.code_prompt

        completed = self.completed

        awaiting_mapping = self.awaiting_mapping


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if account_id is not UNSET:
            field_dict["accountId"] = account_id
        if status is not UNSET:
            field_dict["status"] = status
        if email is not UNSET:
            field_dict["email"] = email
        if error_message is not UNSET:
            field_dict["errorMessage"] = error_message
        if needs_code is not UNSET:
            field_dict["needsCode"] = needs_code
        if code_kind is not UNSET:
            field_dict["codeKind"] = code_kind
        if code_sent_to is not UNSET:
            field_dict["codeSentTo"] = code_sent_to
        if code_channel is not UNSET:
            field_dict["codeChannel"] = code_channel
        if code_prompt is not UNSET:
            field_dict["codePrompt"] = code_prompt
        if completed is not UNSET:
            field_dict["completed"] = completed
        if awaiting_mapping is not UNSET:
            field_dict["awaitingMapping"] = awaiting_mapping

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        account_id = d.pop("accountId", UNSET)

        _status = d.pop("status", UNSET)
        status: GetExpediaLoginStatusResponse200Status | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = GetExpediaLoginStatusResponse200Status(_status)




        def _parse_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        email = _parse_email(d.pop("email", UNSET))


        def _parse_error_message(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        error_message = _parse_error_message(d.pop("errorMessage", UNSET))


        needs_code = d.pop("needsCode", UNSET)

        _code_kind = d.pop("codeKind", UNSET)
        code_kind: GetExpediaLoginStatusResponse200CodeKind | Unset
        if isinstance(_code_kind,  Unset):
            code_kind = UNSET
        else:
            code_kind = GetExpediaLoginStatusResponse200CodeKind(_code_kind)




        def _parse_code_sent_to(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        code_sent_to = _parse_code_sent_to(d.pop("codeSentTo", UNSET))


        _code_channel = d.pop("codeChannel", UNSET)
        code_channel: GetExpediaLoginStatusResponse200CodeChannel | Unset
        if isinstance(_code_channel,  Unset):
            code_channel = UNSET
        else:
            code_channel = GetExpediaLoginStatusResponse200CodeChannel(_code_channel)




        def _parse_code_prompt(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        code_prompt = _parse_code_prompt(d.pop("codePrompt", UNSET))


        completed = d.pop("completed", UNSET)

        awaiting_mapping = d.pop("awaitingMapping", UNSET)

        get_expedia_login_status_response_200 = cls(
            account_id=account_id,
            status=status,
            email=email,
            error_message=error_message,
            needs_code=needs_code,
            code_kind=code_kind,
            code_sent_to=code_sent_to,
            code_channel=code_channel,
            code_prompt=code_prompt,
            completed=completed,
            awaiting_mapping=awaiting_mapping,
        )


        get_expedia_login_status_response_200.additional_properties = d
        return get_expedia_login_status_response_200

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
