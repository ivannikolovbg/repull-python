from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.get_expedia_connection_response_200_data_accounts_item_status import GetExpediaConnectionResponse200DataAccountsItemStatus
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.get_expedia_connection_response_200_data_accounts_item_code_required import GetExpediaConnectionResponse200DataAccountsItemCodeRequired





T = TypeVar("T", bound="GetExpediaConnectionResponse200DataAccountsItem")



@_attrs_define
class GetExpediaConnectionResponse200DataAccountsItem:
    """ 
        Attributes:
            account_id (str | Unset):  Example: expedia:1.
            account_name (None | str | Unset):
            email (None | str | Unset):
            status (GetExpediaConnectionResponse200DataAccountsItemStatus | Unset):
            session_status (None | str | Unset):
            error_message (None | str | Unset):
            properties (int | Unset):
            syncing_properties (int | Unset):
            linked_units (int | Unset):
            connected_at (None | str | Unset):
            last_successful_call_at (None | str | Unset):
            last_synced_at (None | str | Unset):
            fix_url (str | Unset):
            code_required (GetExpediaConnectionResponse200DataAccountsItemCodeRequired | Unset): Set while Expedia waits for
                a code (`sign_in`: emailed on a new device; `mfa`: a step-up verification by text or email) — send it to `POST
                /v1/connect/expedia-login/code`.
     """

    account_id: str | Unset = UNSET
    account_name: None | str | Unset = UNSET
    email: None | str | Unset = UNSET
    status: GetExpediaConnectionResponse200DataAccountsItemStatus | Unset = UNSET
    session_status: None | str | Unset = UNSET
    error_message: None | str | Unset = UNSET
    properties: int | Unset = UNSET
    syncing_properties: int | Unset = UNSET
    linked_units: int | Unset = UNSET
    connected_at: None | str | Unset = UNSET
    last_successful_call_at: None | str | Unset = UNSET
    last_synced_at: None | str | Unset = UNSET
    fix_url: str | Unset = UNSET
    code_required: GetExpediaConnectionResponse200DataAccountsItemCodeRequired | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_expedia_connection_response_200_data_accounts_item_code_required import GetExpediaConnectionResponse200DataAccountsItemCodeRequired
        account_id = self.account_id

        account_name: None | str | Unset
        if isinstance(self.account_name, Unset):
            account_name = UNSET
        else:
            account_name = self.account_name

        email: None | str | Unset
        if isinstance(self.email, Unset):
            email = UNSET
        else:
            email = self.email

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value


        session_status: None | str | Unset
        if isinstance(self.session_status, Unset):
            session_status = UNSET
        else:
            session_status = self.session_status

        error_message: None | str | Unset
        if isinstance(self.error_message, Unset):
            error_message = UNSET
        else:
            error_message = self.error_message

        properties = self.properties

        syncing_properties = self.syncing_properties

        linked_units = self.linked_units

        connected_at: None | str | Unset
        if isinstance(self.connected_at, Unset):
            connected_at = UNSET
        else:
            connected_at = self.connected_at

        last_successful_call_at: None | str | Unset
        if isinstance(self.last_successful_call_at, Unset):
            last_successful_call_at = UNSET
        else:
            last_successful_call_at = self.last_successful_call_at

        last_synced_at: None | str | Unset
        if isinstance(self.last_synced_at, Unset):
            last_synced_at = UNSET
        else:
            last_synced_at = self.last_synced_at

        fix_url = self.fix_url

        code_required: dict[str, Any] | Unset = UNSET
        if not isinstance(self.code_required, Unset):
            code_required = self.code_required.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if account_id is not UNSET:
            field_dict["accountId"] = account_id
        if account_name is not UNSET:
            field_dict["accountName"] = account_name
        if email is not UNSET:
            field_dict["email"] = email
        if status is not UNSET:
            field_dict["status"] = status
        if session_status is not UNSET:
            field_dict["sessionStatus"] = session_status
        if error_message is not UNSET:
            field_dict["errorMessage"] = error_message
        if properties is not UNSET:
            field_dict["properties"] = properties
        if syncing_properties is not UNSET:
            field_dict["syncingProperties"] = syncing_properties
        if linked_units is not UNSET:
            field_dict["linkedUnits"] = linked_units
        if connected_at is not UNSET:
            field_dict["connectedAt"] = connected_at
        if last_successful_call_at is not UNSET:
            field_dict["lastSuccessfulCallAt"] = last_successful_call_at
        if last_synced_at is not UNSET:
            field_dict["lastSyncedAt"] = last_synced_at
        if fix_url is not UNSET:
            field_dict["fixUrl"] = fix_url
        if code_required is not UNSET:
            field_dict["codeRequired"] = code_required

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_expedia_connection_response_200_data_accounts_item_code_required import GetExpediaConnectionResponse200DataAccountsItemCodeRequired
        d = dict(src_dict)
        account_id = d.pop("accountId", UNSET)

        def _parse_account_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        account_name = _parse_account_name(d.pop("accountName", UNSET))


        def _parse_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        email = _parse_email(d.pop("email", UNSET))


        _status = d.pop("status", UNSET)
        status: GetExpediaConnectionResponse200DataAccountsItemStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = GetExpediaConnectionResponse200DataAccountsItemStatus(_status)




        def _parse_session_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        session_status = _parse_session_status(d.pop("sessionStatus", UNSET))


        def _parse_error_message(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        error_message = _parse_error_message(d.pop("errorMessage", UNSET))


        properties = d.pop("properties", UNSET)

        syncing_properties = d.pop("syncingProperties", UNSET)

        linked_units = d.pop("linkedUnits", UNSET)

        def _parse_connected_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        connected_at = _parse_connected_at(d.pop("connectedAt", UNSET))


        def _parse_last_successful_call_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        last_successful_call_at = _parse_last_successful_call_at(d.pop("lastSuccessfulCallAt", UNSET))


        def _parse_last_synced_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        last_synced_at = _parse_last_synced_at(d.pop("lastSyncedAt", UNSET))


        fix_url = d.pop("fixUrl", UNSET)

        _code_required = d.pop("codeRequired", UNSET)
        code_required: GetExpediaConnectionResponse200DataAccountsItemCodeRequired | Unset
        if isinstance(_code_required,  Unset):
            code_required = UNSET
        else:
            code_required = GetExpediaConnectionResponse200DataAccountsItemCodeRequired.from_dict(_code_required)




        get_expedia_connection_response_200_data_accounts_item = cls(
            account_id=account_id,
            account_name=account_name,
            email=email,
            status=status,
            session_status=session_status,
            error_message=error_message,
            properties=properties,
            syncing_properties=syncing_properties,
            linked_units=linked_units,
            connected_at=connected_at,
            last_successful_call_at=last_successful_call_at,
            last_synced_at=last_synced_at,
            fix_url=fix_url,
            code_required=code_required,
        )


        get_expedia_connection_response_200_data_accounts_item.additional_properties = d
        return get_expedia_connection_response_200_data_accounts_item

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
